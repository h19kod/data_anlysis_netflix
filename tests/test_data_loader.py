"""
Unit tests for data_loader module.
"""

import unittest
import pandas as pd
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from data_loader import NetflixDataLoader, ValidationError


class TestNetflixDataLoader(unittest.TestCase):
    """Test cases for NetflixDataLoader class."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create sample data for testing
        self.sample_data = pd.DataFrame({
            'show_id': ['s1', 's2', 's3'],
            'type': ['Movie', 'TV Show', 'Movie'],
            'title': ['Test Movie 1', 'Test Show 1', 'Test Movie 2'],
            'director': ['Director A', 'Director B', 'Not Available'],
            'cast': ['Actor 1, Actor 2', 'Actor 3', 'Not Available'],
            'country': ['United States', 'India', 'United Kingdom'],
            'date_added': ['January 1, 2020', 'March 15, 2021', 'Not Available'],
            'release_year': [2019, 2020, 2018],
            'rating': ['PG-13', 'TV-14', 'R'],
            'duration': ['90 min', '1 Season', '120 min'],
            'listed_in': ['Action, Adventure', 'Drama', 'Comedy'],
            'description': ['Test description 1', 'Test description 2', 'Test description 3']
        })
        
    def test_initialization(self):
        """Test loader initialization."""
        loader = NetflixDataLoader("data/netflix_titles.csv")
        self.assertIsNotNone(loader)
        self.assertEqual(str(loader.data_path), "data/netflix_titles.csv")
    
    def test_get_data_summary_with_no_data(self):
        """Test that get_data_summary raises error when no data loaded."""
        loader = NetflixDataLoader("data/test.csv")
        with self.assertRaises(ValueError):
            loader.get_data_summary()
    
    def test_validation_report_empty(self):
        """Test that validation report is empty before loading."""
        loader = NetflixDataLoader("data/test.csv")
        report = loader.get_validation_report()
        self.assertEqual(report, {})


class TestDataFrameOperations(unittest.TestCase):
    """Test DataFrame operations."""
    
    def test_dataframe_creation(self):
        """Test basic DataFrame operations."""
        df = pd.DataFrame({
            'A': [1, 2, 3],
            'B': ['a', 'b', 'c']
        })
        self.assertEqual(len(df), 3)
        self.assertEqual(list(df.columns), ['A', 'B'])


if __name__ == '__main__':
    unittest.main()
