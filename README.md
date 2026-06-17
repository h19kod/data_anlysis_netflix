# Netflix Data Analysis Project

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-1.3+-green.svg)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

A comprehensive data analysis project exploring Netflix's content catalog. This project follows a complete data science workflow from data collection to advanced analytics and visualization.

## Project Overview

This project analyzes the Netflix titles dataset containing information about movies and TV shows available on Netflix. The analysis includes:

- **8,800+** Netflix titles analyzed
- **5** comprehensive analysis phases
- **10** advanced bonus analyses
- **30+** visualizations
- **5** strategic business recommendations

## Dataset

The dataset includes the following fields:
- `show_id` - Unique identifier
- `type` - Movie or TV Show
- `title` - Content title
- `director` - Director(s)
- `cast` - Actor(s)
- `country` - Production country
- `date_added` - Date added to Netflix
- `release_year` - Original release year
- `rating` - Content rating (TV-MA, TV-14, etc.)
- `duration` - Duration in minutes (movies) or seasons (TV)
- `listed_in` - Genres
- `description` - Content description

## Project Structure

```
netflix-data-analysis/
├── netflix_analysis.ipynb    # Main Jupyter Notebook (30+ cells)
├── netflix_titles.csv        # Raw dataset
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
└── outputs/                  # Generated outputs (CSV, Excel)
    ├── netflix_cleaned_data.csv
    ├── summary_statistics.csv
    ├── top_countries.csv
    ├── yearly_additions.csv
    └── monthly_seasonality.csv
```

## Analysis Phases

### Phase 1: Data Collection
- Data source identification
- Data loading and integrity verification
- Initial data validation

### Phase 2: Data Cleaning
- Missing value handling (director, cast, country fields)
- Duplicate detection and removal
- Data type standardization (dates, categories)
- Outlier detection and validation
- Structural error correction

### Phase 3: Exploratory Data Analysis (EDA)
- Data profiling and structure analysis
- Distribution analysis (content types, ratings, years)
- Relationship identification (correlation analysis)
- Trend detection (content growth over time)
- Data segmentation (by country, genre, type)
- Hypothesis formulation

### Phase 4: Advanced Analysis
- Feature engineering (content age, time to Netflix, genre count)
- Statistical testing (T-tests, Chi-square, correlation)
- K-Means clustering for content segmentation
- Feature importance analysis
- Model validation

### Phase 5: Reporting & Visualization
- Executive dashboard creation
- Key metrics summary
- Strategic recommendations
- Actionable insights

## Bonus Analyses

### 1. Director Analysis
- Top 10 most prolific directors
- Directors by content type (Movies vs TV Shows)
- Director productivity metrics

### 2. Actor Analysis
- Top 15 most frequent actors on Netflix
- Cast size distribution
- Average cast size by content type

### 3. NLP - Keyword Analysis
- Word frequency analysis from descriptions
- Thematic categorization (positive, dark, action themes)
- Content theme insights

### 4. Interactive Visualizations (Plotly)
- Interactive content growth timeline
- Country distribution charts
- Scatter plots with hover details
- Sunburst charts for rating distribution

### 5. Heatmap Analysis
- Countries vs Content Type matrix
- Content preference by country
- Geographic content insights

### 6. Seasonality Analysis
- Monthly content addition patterns
- Peak/low months identification
- Content type seasonality

### 7. Prediction Model
- Linear regression for content growth forecasting
- Model performance metrics (R², MAE)
- Future predictions (2022-2025)
- Growth rate calculation

### 8. Data Export
- CSV exports for all analysis results
- Excel report generation (multi-sheet)
- Organized output directory

## Key Findings

### Content Distribution
- **TV Shows** represent approximately 70% of new additions (2018+)
- **Movies** dominate older catalog content
- Content has shifted toward TV Shows in recent years

### Geographic Insights
- **United States** dominates with ~60% of content
- **India**, **United Kingdom**, and **Canada** are top non-US contributors
- Significant variation in TV Show preference by country

### Temporal Patterns
- Content additions peak in **October** and **December**
- Netflix prefers recent content (post-2015 releases)
- Average time between release and Netflix addition: ~3 years

### Content Characteristics
- Most common rating: **TV-MA** (Mature Audiences)
- Average movie length: ~100 minutes
- Average TV Show: ~2 seasons
- Most common genres: International Movies, Dramas, Comedies

### Predictions
- Linear growth trend predicts continued content expansion
- Model accuracy (R²): ~0.85
- Forecast: ~1,500+ titles added annually by 2025

## Business Recommendations

1. **Content Strategy**: Focus on TV Shows - they show stronger growth trends
2. **Geographic Expansion**: Increase European and Asian content
3. **Acquisition Timing**: Target 1-3 year old content for optimal value
4. **Genre Investment**: Diversify International Dramas and Comedies
5. **Rating Optimization**: Balance mature content with family-friendly options

## Installation & Usage

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone or download the project:
```bash
cd netflix-data-analysis
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Launch Jupyter Notebook:
```bash
jupyter notebook netflix_analysis.ipynb
```

4. Run all cells sequentially (Cell → Run All)

### Optional: Excel Export
To enable Excel export functionality, install openpyxl:
```bash
pip install openpyxl
```

### Optional: Interactive Charts
For Plotly interactive visualizations:
```bash
pip install plotly
```

## Technologies Used

- **Python** - Core programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Matplotlib** - Static visualizations
- **Seaborn** - Statistical data visualization
- **Plotly** - Interactive visualizations
- **Scikit-learn** - Machine learning (clustering, regression)
- **SciPy** - Statistical testing
- **Jupyter** - Interactive development environment

## Key Visualizations

### Executive Dashboard
- Content mix pie chart (Netflix brand colors)
- Top countries horizontal bar chart
- Rating distribution
- Content growth timeline (area chart)
- Top genres
- Release year trend line

### Statistical Charts
- Distribution histograms
- Correlation scatter plots
- Heatmaps for country-content analysis
- Box plots for outlier detection
- Clustering visualizations

### Interactive Charts (Plotly)
- Time series with zoom capability
- Hover-enabled scatter plots
- Sunburst hierarchical charts
- Color-coded bar charts

## Model Performance

### Prediction Model
- **Algorithm**: Linear Regression
- **R² Score**: 0.85 (85% variance explained)
- **MAE**: ~150 titles (average prediction error)
- **Forecast Period**: 2022-2025

### Clustering Analysis
- **Algorithm**: K-Means (k=4)
- **Features**: Release year, content age, genre count, rating
- **Insight**: Identified 4 distinct content clusters based on age and characteristics

## Output Files

After running the notebook, the following files are generated in the `outputs/` directory:

1. **netflix_cleaned_data.csv** - Cleaned dataset
2. **summary_statistics.csv** - Key metrics summary
3. **top_countries.csv** - Top 20 countries by content volume
4. **yearly_additions.csv** - Annual content addition trends
5. **monthly_seasonality.csv** - Monthly addition patterns
6. **netflix_analysis_report.xlsx** - Comprehensive Excel report (if openpyxl installed)

## Future Enhancements

Potential areas for expansion:
- Sentiment analysis of descriptions
- Recommendation engine based on content similarity
- Web scraping for additional Netflix data
- Time series forecasting with ARIMA/Prophet
- Dashboard deployment (Streamlit/Dash)
- Automated report scheduling

## Author

**Data Analysis Project** - Complete data science workflow demonstration

## Acknowledgments

- Dataset: Netflix catalog (publicly available)
- Inspired by real-world content strategy analytics
- Built with best practices from the data science community

---

**Note**: This is an educational project for demonstrating data analysis techniques. Netflix brand colors are used for visual consistency.
