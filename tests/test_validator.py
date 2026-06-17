"""
Unit tests for data_validator module.
"""

import unittest
import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from data_validator import DataValidator, ValidationError


class TestDataValidator(unittest.TestCase):
    """Test cases for DataValidator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.sample_df = pd.DataFrame({
            'show_id': ['s1', 's2', 's3', 's4'],
            'type': ['Movie', 'TV Show', 'Movie', 'Invalid'],
            'title': ['Title 1', 'Title 2', 'Title 3', 'Title 4'],
            'director': ['Director A', None, 'Director C', 'Director D'],
            'cast': ['Actor 1', 'Actor 2', None, 'Actor 4'],
            'country': ['USA', None, 'UK', 'Canada'],
            'date_added': ['2020-01-01', '2020-02-01', '2020-03-01', '2020-04-01'],
            'release_year': [2019, 2020, 2025, 1800],  # 2025 and 1800 are suspicious
            'rating': ['PG-13', 'TV-MA', 'Invalid', 'G'],
            'duration': ['90 min', '2 Seasons', '100 min', 'invalid'],
            'listed_in': ['Action', 'Drama', 'Comedy', 'Horror'],
            'description': ['Desc 1', 'Desc 2', 'Desc 3', 'Desc 4']
        })
        self.validator = DataValidator(self.sample_df)
    
    def test_initialization(self):
        """Test validator initialization."""
        self.assertEqual(self.validator.original_shape, (4, 12))
        self.assertEqual(len(self.validator.errors), 0)
        self.assertEqual(len(self.validator.warnings), 0)
    
    def test_validate_schema_success(self):
        """Test schema validation with correct columns."""
        result = self.validator.validate_schema()
        self.assertTrue(result)
    
    def test_validate_schema_failure(self):
        """Test schema validation with missing columns."""
        bad_df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
        validator = DataValidator(bad_df)
        
        with self.assertRaises(ValidationError):
            validator.validate_schema()
    
    def test_handle_missing_values(self):
        """Test missing value handling."""
        initial_missing = self.validator.df.isnull().sum().sum()
        self.validator._handle_missing_values()
        final_missing = self.validator.df.isnull().sum().sum()
        
        # Missing values should be filled (except date_added)
        self.assertLess(final_missing, initial_missing)
    
    def test_validate_business_rules(self):
        """Test business rules validation."""
        results = self.validator.validate_business_rules()
        
        # Should have results for movie_duration, tv_duration, release_year_range
        self.assertIn('movie_duration', results)
        self.assertIn('tv_duration', results)
        self.assertIn('release_year_range', results)
        
        # Our test data has invalid entries
        self.assertFalse(results['release_year_range']['valid'])
    
    def test_get_validation_report(self):
        """Test validation report generation."""
        report = self.validator.get_validation_report()
        
        self.assertIn('summary', report)
        self.assertIn('cleaning_statistics', report)
        self.assertIn('validation_log', report)
        self.assertIn('errors', report)
        self.assertIn('warnings', report)


class TestCleaningOperations(unittest.TestCase):
    """Test data cleaning operations."""
    
    def test_duplicate_removal(self):
        """Test duplicate removal."""
        df_with_dupes = pd.DataFrame({
            'A': [1, 2, 2, 3],
            'B': ['a', 'b', 'b', 'c']
        })
        
        validator = DataValidator(df_with_dupes)
        initial_len = len(validator.df)
        validator._remove_duplicates()
        final_len = len(validator.df)
        
        self.assertLess(final_len, initial_len)


if __name__ == '__main__':
    unittest.main()
