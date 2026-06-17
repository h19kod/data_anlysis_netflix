"""
Data Validation Module for Netflix Analysis

Provides comprehensive validation and cleaning functionality
with proper error handling and logging.
"""

import pandas as pd
import numpy as np
import logging
from typing import Dict, List, Optional, Tuple, Any, Union
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


class ValidationError(Exception):
    """Custom exception for data validation errors."""
    pass


class DataValidator:
    """
    Professional data validator for Netflix dataset.
    
    Handles data quality checks, cleaning operations, and validation
    with detailed reporting and error handling.
    
    Attributes:
        df (pd.DataFrame): Dataset to validate
        validation_log (List): Log of all validation operations
        errors (List): List of validation errors
        warnings (List): List of validation warnings
    
    Example:
        >>> validator = DataValidator(df)
        >>> clean_df = validator.clean()
        >>> report = validator.get_validation_report()
    """
    
    # Business rules for validation
    VALID_RATINGS = {
        'G', 'PG', 'PG-13', 'R', 'NC-17',
        'TV-Y', 'TV-Y7', 'TV-G', 'TV-PG', 
        'TV-14', 'TV-MA', 'Not Rated'
    }
    
    VALID_TYPES = {'Movie', 'TV Show'}
    
    MIN_YEAR = 1900
    MAX_YEAR = datetime.now().year + 1
    
    def __init__(self, df: pd.DataFrame) -> None:
        """
        Initialize validator with dataset.
        
        Args:
            df: DataFrame to validate
        """
        self.df = df.copy()
        self.original_shape = df.shape
        self.validation_log: List[Dict[str, Any]] = []
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.cleaning_stats: Dict[str, int] = {}
        
        logger.info(f"DataValidator initialized with {self.original_shape[0]} records")
    
    def validate_schema(self) -> bool:
        """
        Validate that all required columns exist.
        
        Returns:
            bool: True if schema is valid
            
        Raises:
            ValidationError: If required columns are missing
        """
        required_cols = [
            'show_id', 'type', 'title', 'director', 'cast',
            'country', 'date_added', 'release_year', 'rating',
            'duration', 'listed_in', 'description'
        ]
        
        missing = [col for col in required_cols if col not in self.df.columns]
        
        if missing:
            error_msg = f"Missing required columns: {missing}"
            self.errors.append(error_msg)
            logger.error(error_msg)
            raise ValidationError(error_msg)
        
        self._log_operation("schema_validation", "success", 
                          f"All {len(required_cols)} required columns present")
        return True
    
    def validate_data_types(self) -> Dict[str, bool]:
        """
        Validate and convert data types.
        
        Returns:
            Dict with validation results per column
        """
        results = {}
        
        # Validate release_year is numeric
        try:
            self.df['release_year'] = pd.to_numeric(
                self.df['release_year'], errors='coerce'
            )
            invalid_years = self.df['release_year'].isnull().sum()
            results['release_year'] = invalid_years == 0
            if invalid_years > 0:
                self.warnings.append(f"{invalid_years} invalid release years converted to NaN")
        except Exception as e:
            self.errors.append(f"Error validating release_year: {str(e)}")
            results['release_year'] = False
        
        # Validate type values
        invalid_types = self.df[~self.df['type'].isin(self.VALID_TYPES)]
        if len(invalid_types) > 0:
            self.warnings.append(f"{len(invalid_types)} records with invalid type values")
            results['type'] = False
        else:
            results['type'] = True
        
        # Validate rating values
        invalid_ratings = self.df[~self.df['rating'].isin(self.VALID_RATINGS)]
        if len(invalid_ratings) > 0:
            self.warnings.append(f"{len(invalid_ratings)} records with invalid ratings")
            results['rating'] = False
        else:
            results['rating'] = True
        
        self._log_operation("data_type_validation", "completed", 
                          f"Validated {len(results)} columns")
        return results
    
    def validate_business_rules(self) -> Dict[str, Any]:
        """
        Validate business logic rules.
        
        Returns:
            Dict with validation results
        """
        results = {}
        
        # Rule 1: Movies should have 'min' in duration
        movies = self.df[self.df['type'] == 'Movie']
        invalid_movies = movies[~movies['duration'].str.contains('min', na=False)]
        results['movie_duration'] = {
            'valid': len(invalid_movies) == 0,
            'invalid_count': len(invalid_movies),
            'message': f"{len(invalid_movies)} movies without 'min' in duration"
        }
        
        # Rule 2: TV Shows should have 'Season' in duration
        tv_shows = self.df[self.df['type'] == 'TV Show']
        invalid_tv = tv_shows[~tv_shows['duration'].str.contains('Season', na=False)]
        results['tv_duration'] = {
            'valid': len(invalid_tv) == 0,
            'invalid_count': len(invalid_tv),
            'message': f"{len(invalid_tv)} TV shows without 'Season' in duration"
        }
        
        # Rule 3: Release year within reasonable range
        invalid_years = self.df[
            (self.df['release_year'] < self.MIN_YEAR) | 
            (self.df['release_year'] > self.MAX_YEAR)
        ]
        results['release_year_range'] = {
            'valid': len(invalid_years) == 0,
            'invalid_count': len(invalid_years),
            'message': f"{len(invalid_years)} records with suspicious release years"
        }
        
        self._log_operation("business_rules_validation", "completed", 
                          f"Checked {len(results)} business rules")
        return results
    
    def clean(self, 
              handle_missing: bool = True,
              remove_duplicates: bool = True,
              standardize_dates: bool = True) -> pd.DataFrame:
        """
        Execute full cleaning pipeline.
        
        Args:
            handle_missing: Fill or flag missing values
            remove_duplicates: Remove duplicate records
            standardize_dates: Convert date_added to datetime
            
        Returns:
            Cleaned DataFrame
        """
        logger.info("Starting data cleaning pipeline...")
        initial_count = len(self.df)
        
        if handle_missing:
            self._handle_missing_values()
        
        if remove_duplicates:
            self._remove_duplicates()
        
        if standardize_dates:
            self._standardize_dates()
        
        # Additional cleaning steps
        self._extract_features()
        self._clean_country_field()
        
        final_count = len(self.df)
        removed = initial_count - final_count
        
        self.cleaning_stats = {
            'initial_records': initial_count,
            'final_records': final_count,
            'removed_records': removed,
            'missing_values_filled': self.df.isnull().sum().sum()
        }
        
        logger.info(f"Cleaning complete: {final_count} records ({removed} removed)")
        self._log_operation("data_cleaning", "success", 
                          f"Cleaned {initial_count} → {final_count} records")
        
        return self.df
    
    def _handle_missing_values(self) -> None:
        """Handle missing values according to strategy."""
        logger.info("Handling missing values...")
        
        missing_before = self.df.isnull().sum().sum()
        
        # Fill strategy
        self.df['director'] = self.df['director'].fillna('Not Available')
        self.df['cast'] = self.df['cast'].fillna('Not Available')
        self.df['country'] = self.df['country'].fillna('Unknown')
        self.df['rating'] = self.df['rating'].fillna('Not Rated')
        
        missing_after = self.df.isnull().sum().sum()
        filled = missing_before - missing_after
        
        self._log_operation("handle_missing", "success", f"Filled {filled} missing values")
        logger.info(f"Filled {filled} missing values")
    
    def _remove_duplicates(self) -> None:
        """Remove duplicate records."""
        logger.info("Checking for duplicates...")
        
        before = len(self.df)
        self.df = self.df.drop_duplicates()
        after = len(self.df)
        removed = before - after
        
        if removed > 0:
            logger.info(f"Removed {removed} duplicate records")
            self._log_operation("remove_duplicates", "success", f"Removed {removed} duplicates")
        else:
            logger.info("No duplicates found")
    
    def _standardize_dates(self) -> None:
        """Convert and extract date features."""
        logger.info("Standardizing dates...")
        
        self.df['date_added'] = pd.to_datetime(self.df['date_added'], errors='coerce')
        self.df['year_added'] = self.df['date_added'].dt.year
        self.df['month_added'] = self.df['date_added'].dt.month
        
        valid_dates = self.df['date_added'].notna().sum()
        self._log_operation("standardize_dates", "success", 
                          f"Converted {valid_dates} dates")
    
    def _extract_features(self) -> None:
        """Extract additional features from data."""
        # Content age
        current_year = datetime.now().year
        self.df['content_age'] = current_year - self.df['release_year']
        
        # Time to Netflix
        self.df['time_to_netflix'] = self.df['year_added'] - self.df['release_year']
        
        # Genre count
        self.df['genre_count'] = self.df['listed_in'].str.split(', ').str.len()
    
    def _clean_country_field(self) -> None:
        """Extract primary country from country field."""
        self.df['primary_country'] = self.df['country'].str.split(',').str[0].str.strip()
    
    def _log_operation(self, operation: str, status: str, message: str) -> None:
        """Log a validation operation."""
        self.validation_log.append({
            'operation': operation,
            'status': status,
            'message': message,
            'timestamp': datetime.now().isoformat()
        })
    
    def get_validation_report(self) -> Dict[str, Any]:
        """
        Generate comprehensive validation report.
        
        Returns:
            Dict with complete validation report
        """
        return {
            'summary': {
                'original_shape': self.original_shape,
                'final_shape': self.df.shape if self.df is not None else None,
                'total_operations': len(self.validation_log),
                'errors_count': len(self.errors),
                'warnings_count': len(self.warnings)
            },
            'cleaning_statistics': self.cleaning_stats,
            'validation_log': self.validation_log,
            'errors': self.errors,
            'warnings': self.warnings
        }
    
    def save_validation_report(self, output_path: str = "outputs/validation_report.json") -> None:
        """Save validation report to file."""
        import json
        
        report = self.get_validation_report()
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        logger.info(f"Validation report saved to {output_file}")
