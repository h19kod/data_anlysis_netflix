# Netflix Data Analysis

A comprehensive exploratory data analysis (EDA) of Netflix's catalog of movies and TV shows. This project uncovers patterns in content types, ratings, genres, directors, actors, and upload trends using Python data science libraries.

## Dataset

- **Source**: [Netflix Movies and TV Shows](https://www.kaggle.com/datasets/imtkaggleteam/netflix) (Kaggle)
- **Records**: 7,787 titles
- **Features**: 12 columns (show_id, type, title, director, cast, country, date_added, release_year, rating, duration, genres, description)

## Project Workflow

### 1. Environment Setup
- Imported core libraries: `pandas`, `numpy`, `matplotlib`, `seaborn`
- Configured plotting style with `whitegrid` theme

### 2. Data Loading & Inspection
- Loaded dataset from Kaggle path
- Inspected shape (7,787 rows × 12 columns)
- Reviewed column data types and non-null counts
- Identified missing values in `director` (2,389), `cast` (718), `country` (507), `date_added` (10), `rating` (7)

### 3. Data Cleaning
- Filled missing `director` and `cast` with descriptive placeholders
- Imputed missing `country` with the mode (most frequent country)
- Converted `date_added` to datetime format
- Dropped remaining rows with nulls in critical columns
- Extracted `year_added` and `month_added` features from `date_added`

### 4. Exploratory Data Analysis (EDA)

#### Content Distribution
- **Movies**: 69.2% of catalog
- **TV Shows**: 30.8% of catalog
- Most common rating: **TV-MA** (2,863 titles)

#### Visualizations Produced
| Chart | Description |
|-------|-------------|
| Content Type Distribution | Bar chart of Movies vs TV Shows |
| Ratings Distribution | Horizontal bar chart of all maturity ratings |
| Content Added by Year | Grouped bar chart split by type |
| Top 15 Genres | Bar chart of most popular genres |
| Content Age When Added | Histogram of years between release and Netflix upload |
| Release Year by Type | Box plot of release year distributions |
| Top 10 Directors | Bar chart of most frequent directors |
| Top 10 Actors | Bar chart of most frequent cast members |
| Director-Actor Collaborations | Top 5 recurring duos |
| Upload Heatmap | Month vs Year heatmap of content additions |
| Word Cloud | Word cloud from all content descriptions |

### 5. Feature Engineering
- Created `age_when_added` = `year_added` - `release_year`
- Filtered out data entry errors (negative ages)

### 6. Key Insights

| Insight | Value |
|---------|-------|
| Total titles analyzed | 7,758 |
| Movie percentage | 69.2% |
| TV Show percentage | 30.8% |
| Most prevalent rating | TV-MA |
| Top producing country | United States |
| Content year range | 1925–2021 |
| Top director | S.S. Rajamouli (7 collaborations with multiple actors) |
| Peak upload month | November 2019 (271 titles) |

### 7. Data Export
- Cleaned dataset exported as `cleaned_netflix_data.csv`

## Technologies Used

- **Python 3** (Kaggle environment)
- **pandas** — Data manipulation and cleaning
- **numpy** — Numerical operations
- **matplotlib** — Plotting and visualization
- **seaborn** — Statistical data visualization
- **wordcloud** — Word cloud generation

## How to Run

### Option 1: Kaggle
1. Upload the notebook to [Kaggle](https://www.kaggle.com/code)
2. Attach the [Netflix dataset](https://www.kaggle.com/datasets/imtkaggleteam/netflix)
3. Run all cells sequentially

### Option 2: Local
1. Clone this repository:
   ```bash
   git clone https://github.com/h19kod/data_anlysis_netflix.git
   ```
2. Install dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn wordcloud
   ```
3. Download the dataset from Kaggle and update the file path in the notebook
4. Open and run the notebook:
   ```bash
   jupyter notebook notebooks/netflix_anlysis.ipynb
   ```

## Project Structure

```
data_anlysis_netflix/
├── notebooks/
│   └── netflix_anlysis.ipynb   # Main analysis notebook
└── README.md
```

## Key Findings Summary

```
==================================================
          NETFLIX DATASET SUMMARY REPORT
==================================================
• Total Analyzed Titles:      7,758
• Catalog Composition:        69.2% Movies / 30.8% TV Shows
• Most Prevalent Rating:      TV-MA
• Top Producing Country:      United States
• Content Spans Across Years: 1925 to 2021
==================================================
```

## License

This project is for educational purposes. The dataset is publicly available on Kaggle.
