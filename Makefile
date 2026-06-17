# Netflix Data Analysis - Makefile
# Provides convenient commands for project management

.PHONY: help install test clean run notebook lint format

# Default target
help:
	@echo "Netflix Data Analysis - Available Commands:"
	@echo ""
	@echo "  make install     - Install project dependencies"
	@echo "  make test        - Run all unit tests"
	@echo "  make test-verbose - Run tests with verbose output"
	@echo "  make notebook    - Launch Jupyter Notebook"
	@echo "  make run         - Run main analysis (if created)"
	@echo "  make clean       - Clean generated files"
	@echo "  make lint        - Run code linting"
	@echo "  make format      - Format code with black"
	@echo "  make setup       - Full project setup"
	@echo "  make report      - Generate analysis report"
	@echo ""

# Install dependencies
install:
	@echo "Installing dependencies..."
	pip install -r requirements.txt
	@echo "Installation complete!"

# Run all tests
test:
	@echo "Running unit tests..."
	python -m pytest tests/ -v
	@echo "Tests complete!"

# Run tests with coverage
test-coverage:
	@echo "Running tests with coverage..."
	python -m pytest tests/ --cov=src --cov-report=html
	@echo "Coverage report generated in htmlcov/"

# Run verbose tests
test-verbose:
	@echo "Running tests (verbose)..."
	python -m pytest tests/ -vv

# Launch Jupyter Notebook
notebook:
	@echo "Starting Jupyter Notebook..."
	jupyter notebook notebooks/

# Clean generated files
clean:
	@echo "Cleaning generated files..."
	rm -rf outputs/*.csv
	rm -rf outputs/*.xlsx
	rm -rf outputs/*.json
	rm -rf outputs/*.png
	rm -rf outputs/*.log
	rm -rf __pycache__
	rm -rf src/__pycache__
	rm -rf tests/__pycache__
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	@echo "Cleanup complete!"

# Run linting (requires flake8)
lint:
	@echo "Running linter..."
	flake8 src/ tests/ --max-line-length=100 --ignore=E501,W503
	@echo "Linting complete!"

# Format code (requires black)
format:
	@echo "Formatting code..."
	black src/ tests/ --line-length=100
	@echo "Formatting complete!"

# Full setup
setup: install
	@echo "Creating necessary directories..."
	mkdir -p data
	mkdir -p outputs
	mkdir -p docs
	@echo "Setup complete! Ready to analyze."

# Generate report
report:
	@echo "Generating analysis report..."
	python -c "from src.data_loader import NetflixDataLoader; \
		from src.data_validator import DataValidator; \
		from src.analyzer import NetflixAnalyzer; \
		loader = NetflixDataLoader(); \
		df = loader.load(); \
		validator = DataValidator(df); \
		clean_df = validator.clean(); \
		validator.save_validation_report(); \
		analyzer = NetflixAnalyzer(clean_df); \
		analyzer.generate_insights(); \
		analyzer.export_results(); \
		print('Report generated in outputs/')"

# Check Python version
check-python:
	@python --version
	@echo "Python version check complete"

# Run quick analysis
quick:
	@echo "Running quick analysis..."
	python -c "import pandas as pd; \
		df = pd.read_csv('data/netflix_titles.csv'); \
		print(f'Dataset: {len(df)} records'); \
		print(f'Columns: {list(df.columns)}'); \
		print(f'Types: {df[\"type\"].value_counts().to_dict()}')"

# Development commands
# Install dev dependencies
dev-install:
	pip install -r requirements.txt
	pip install pytest pytest-cov flake8 black

# Run all checks before commit
check: lint test
	@echo "All checks passed!"
