# Project Structure

This document describes the professional structure of the Netflix Data Analysis project.

## Directory Structure

```
netflix-data-analysis/
│
├── .github/                    # GitHub configuration
│   └── workflows/               # GitHub Actions CI/CD
│       └── tests.yml           # Automated testing workflow
│
├── data/                       # Data files
│   ├── .gitkeep               # Keep directory in git
│   └── netflix_titles.csv    # Dataset (not tracked in git)
│
├── docs/                       # Documentation
│   ├── PROJECT_STRUCTURE.md  # This file
│   └── README.md            # Project documentation
│
├── notebooks/                  # Jupyter notebooks
│   └── netflix_analysis.ipynb # Main analysis notebook
│
├── outputs/                    # Generated outputs
│   ├── .gitkeep              # Keep directory in git
│   ├── *.csv                # Exported CSV files
│   ├── *.xlsx               # Excel reports
│   ├── *.json               # Analysis results
│   └── *.png                # Generated charts
│
├── src/                        # Source code package
│   ├── __init__.py          # Package initialization
│   ├── data_loader.py       # Data loading module
│   ├── data_validator.py    # Data validation module
│   └── analyzer.py          # Analysis module
│
├── tests/                      # Unit tests
│   ├── __init__.py          # Test package
│   ├── test_data_loader.py  # Data loader tests
│   └── test_validator.py    # Validator tests
│
├── .gitignore                 # Git ignore rules
├── config.yaml               # Configuration file
├── LICENSE                   # MIT License
├── Makefile                  # Automation commands
├── README.md                 # Main documentation
├── requirements.txt          # Production dependencies
└── requirements-dev.txt      # Development dependencies
```

## Module Descriptions

### `src/data_loader.py`
- **Purpose**: Professional data loading with validation
- **Class**: `NetflixDataLoader`
- **Features**:
  - CSV file loading with error handling
  - Initial data validation
  - Data summary generation
  - Sample export functionality
  - Logging integration

### `src/data_validator.py`
- **Purpose**: Comprehensive data validation and cleaning
- **Class**: `DataValidator`
- **Features**:
  - Schema validation
  - Data type checking
  - Business rule validation
  - Missing value handling
  - Duplicate removal
  - Date standardization
  - Feature extraction
  - Validation report generation

### `src/analyzer.py`
- **Purpose**: Data analysis and insight generation
- **Class**: `NetflixAnalyzer`
- **Features**:
  - Content distribution analysis
  - Trend analysis over time
  - Director and actor analysis
  - NLP keyword extraction
  - Seasonality analysis
  - Business insight generation
  - Results export

## Configuration

### `config.yaml`
Centralized configuration for:
- Project metadata
- Data paths
- Analysis parameters
- Validation settings
- Logging configuration
- Output settings

## Testing

### Test Organization
- `test_data_loader.py`: Tests for data loading functionality
- `test_validator.py`: Tests for data validation and cleaning
- Uses `unittest` framework
- Includes test fixtures and assertions

### Running Tests
```bash
# Run all tests
make test

# Run with coverage
make test-coverage

# Run verbose tests
make test-verbose
```

## CI/CD Pipeline

### GitHub Actions (`.github/workflows/tests.yml`)
- Runs on push to main/master/develop branches
- Runs on pull requests
- Tests multiple Python versions (3.8, 3.9, 3.10, 3.11)
- Includes linting with flake8
- Includes test coverage reporting
- Validates notebook structure

## Automation (Makefile)

Available commands:
- `make install` - Install dependencies
- `make test` - Run tests
- `make notebook` - Launch Jupyter
- `make clean` - Clean generated files
- `make lint` - Run code linting
- `make format` - Format code with black
- `make setup` - Full project setup
- `make report` - Generate analysis report

## Professional Practices

### Code Quality
- **Type Hints**: All functions have proper type annotations
- **Docstrings**: Google-style docstrings for all classes and methods
- **Logging**: Comprehensive logging instead of print statements
- **Error Handling**: Custom exceptions and proper error handling
- **Unit Tests**: Test coverage for core functionality

### Documentation
- **README.md**: Comprehensive project documentation
- **Inline Comments**: Code is well-commented
- **Docstrings**: Every module, class, and method documented
- **Configuration**: Centralized config file

### Version Control
- **.gitignore**: Properly configured for Python projects
- **.gitkeep**: Preserves empty directories
- **LICENSE**: MIT License included
- **CI/CD**: GitHub Actions for automated testing

## Usage Patterns

### Basic Usage (Notebook)
```python
# In Jupyter Notebook
import sys
sys.path.insert(0, '../src')

from data_loader import NetflixDataLoader
from data_validator import DataValidator
from analyzer import NetflixAnalyzer

# Load data
loader = NetflixDataLoader()
df = loader.load()

# Clean data
validator = DataValidator(df)
clean_df = validator.clean()

# Analyze
analyzer = NetflixAnalyzer(clean_df)
insights = analyzer.generate_insights()
```

### Advanced Usage (Script)
```python
# In a Python script
from src.data_loader import NetflixDataLoader
from src.data_validator import DataValidator
from src.analyzer import NetflixAnalyzer

# Full pipeline
loader = NetflixDataLoader("data/netflix_titles.csv")
df = loader.load(validate=True)

validator = DataValidator(df)
clean_df = validator.clean()
validator.save_validation_report()

analyzer = NetflixAnalyzer(clean_df)
analyzer.analyze_content_distribution()
analyzer.analyze_trends()
analyzer.generate_insights()
analyzer.export_results()
```

## Future Extensions

The modular structure allows easy addition of:
- New analysis modules in `src/`
- New test files in `tests/`
- New notebooks in `notebooks/`
- New documentation in `docs/`
- Additional CI/CD workflows in `.github/workflows/`
