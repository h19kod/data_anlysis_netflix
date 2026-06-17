"""
Data Loader Module for Netflix Analysis

This module handles loading, initial processing, and basic validation
of the Netflix dataset.
"""

import pandas as pd
import logging
from pathlib import Path
from typing import Optional, Tuple, Dict, Any
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class NetflixDataLoader:
    """
    Professional data loader for Netflix catalog dataset.
    
    This class handles loading, initial validation, and basic preprocessing
    of Netflix data with proper error handling and logging.
    
    Attributes:
        data_path (Path): Path to the data directory
        raw_df (pd.DataFrame): Original unmodified dataset
        df (pd.DataFrame): Working dataset
    
    Example:
        >>> loader = NetflixDataLoader("data/netflix_titles.csv")
        >>> df = loader.load()
        >>> print(f"Loaded {len(df)} records")
    """
    
    def __init__(self, file_path: str = "data/netflix_titles.csv") -> None:
        """
        Initialize the data loader.
        
        Args:
            file_path: Path to the Netflix CSV file
        """
        self.data_path = Path(file_path)
        self.raw_df: Optional[pd.DataFrame] = None
        self.df: Optional[pd.DataFrame] = None
        self._validation_results: Dict[str, Any] = {}
        
        logger.info(f"NetflixDataLoader initialized with path: {self.data_path}")
    
    def load(self, validate: bool = True) -> pd.DataFrame:
        """
        Load and optionally validate the Netflix dataset.
        
        Args:
            validate: Whether to perform initial validation
            
        Returns:
            pd.DataFrame: Loaded dataset
            
        Raises:
            FileNotFoundError: If the data file doesn't exist
            pd.errors.EmptyDataError: If the file is empty
        """
        logger.info("Starting data loading process...")
        
        if not self.data_path.exists():
            raise FileNotFoundError(f"Data file not found: {self.data_path}")
        
        try:
            self.raw_df = pd.read_csv(self.data_path)
            self.df = self.raw_df.copy()
            
            logger.info(f"Successfully loaded {len(self.df)} records")
            logger.info(f"Columns: {list(self.df.columns)}")
            
            if validate:
                self._validate_initial()
            
            return self.df
            
        except pd.errors.EmptyDataError:
            logger.error("Data file is empty")
            raise
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            raise
    
    def _validate_initial(self) -> Dict[str, Any]:
        """
        Perform initial validation checks on loaded data.
        
        Returns:
            Dict containing validation results
        """
        logger.info("Performing initial validation...")
        
        results = {
            "total_records": len(self.df),
            "total_columns": len(self.df.columns),
            "has_data": not self.df.empty,
            "columns_present": list(self.df.columns),
            "missing_columns": [],
            "empty_columns": [],
            "timestamp": datetime.now().isoformat()
        }
        
        # Check for expected columns
        expected_cols = {
            'show_id', 'type', 'title', 'director', 'cast', 
            'country', 'date_added', 'release_year', 'rating', 
            'duration', 'listed_in', 'description'
        }
        
        missing = expected_cols - set(self.df.columns)
        if missing:
            results["missing_columns"] = list(missing)
            logger.warning(f"Missing expected columns: {missing}")
        
        # Check for completely empty columns
        empty_cols = self.df.columns[self.df.isnull().all()].tolist()
        if empty_cols:
            results["empty_columns"] = empty_cols
            logger.warning(f"Empty columns found: {empty_cols}")
        
        self._validation_results = results
        logger.info("Initial validation complete")
        
        return results
    
    def get_validation_report(self) -> Dict[str, Any]:
        """
        Get the validation results from the last load operation.
        
        Returns:
            Dict containing validation results
        """
        if not self._validation_results:
            logger.warning("No validation results available. Run load() first.")
        return self._validation_results
    
    def get_data_summary(self) -> Dict[str, Any]:
        """
        Generate a summary of the loaded data.
        
        Returns:
            Dict with data summary statistics
        """
        if self.df is None:
            raise ValueError("No data loaded. Call load() first.")
        
        return {
            "total_records": len(self.df),
            "total_columns": len(self.df.columns),
            "memory_usage_mb": self.df.memory_usage(deep=True).sum() / 1024**2,
            "content_types": self.df['type'].value_counts().to_dict() if 'type' in self.df.columns else {},
            "year_range": {
                "min": int(self.df['release_year'].min()) if 'release_year' in self.df.columns else None,
                "max": int(self.df['release_year'].max()) if 'release_year' in self.df.columns else None
            },
            "missing_values": self.df.isnull().sum().to_dict()
        }
    
    def save_sample(self, n: int = 100, output_path: str = "outputs/sample.csv") -> None:
        """
        Save a random sample of the data for testing.
        
        Args:
            n: Number of records to sample
            output_path: Path to save the sample
        """
        if self.df is None:
            raise ValueError("No data loaded. Call load() first.")
        
        sample = self.df.sample(min(n, len(self.df)))
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        sample.to_csv(output_file, index=False)
        logger.info(f"Saved sample of {len(sample)} records to {output_file}")
