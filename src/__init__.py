"""
Netflix Data Analysis Package

A professional data analysis package for Netflix catalog exploration.
"""

__version__ = "1.0.0"
__author__ = "Data Analyst"
__email__ = "analyst@example.com"

from .data_loader import NetflixDataLoader
from .data_validator import DataValidator
from .analyzer import NetflixAnalyzer

__all__ = [
    "NetflixDataLoader",
    "DataValidator", 
    "NetflixAnalyzer",
]
