# Privacy Vagueness Index

A web mining project that analyzes privacy policies from major tech companies to calculate a "Vagueness Score" and cluster policies based on their characteristics.

## Project Overview

This project implements:
- **Web Scraping**: Collects privacy policy text from 10-15 major tech companies
- **Text Mining**: Analyzes policies using NLP techniques
- **Feature Engineering**: Calculates vagueness scores and readability metrics
- **Clustering**: Groups similar policies using K-Means and visualizes with PCA

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Download NLTK data (if needed):
```python
import nltk
nltk.download('punkt')
```

## Usage

### Step 1: Scrape Privacy Policies
```bash
python scraper.py
```

This will:
- Attempt to scrape privacy policies from company URLs
- Save raw text to `data/policies/`
- Use fallback files from `data/fallback/` if scraping fails

### Step 2: Run Analysis
```bash
python analysis.py
```

This will:
- Calculate vagueness scores for each policy
- Perform clustering analysis
- Generate visualizations
- Save results to `results/`

## Output Files

- `results/vagueness_ranking.csv` - Ranking of companies by vagueness score
- `results/cluster_plot.png` - 2D visualization of policy clusters
- `data/policies/*.txt` - Raw policy text files
- `data/policies/metadata.json` - Metadata about scraped policies

## Fallback Mechanism

If scraping fails for any company, you can manually copy their privacy policy text to:
```
data/fallback/<company_name>.txt
```

The scraper will automatically use these files if direct scraping fails.

## Project Structure

```
privacy_vagueness_index/
├── scraper.py              # Web scraping module
├── analysis.py             # Analysis and clustering module
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── project_report.md      # Comprehensive project documentation
├── data/
│   ├── policies/          # Scraped policy texts
│   └── fallback/          # Manual fallback files
└── results/               # Analysis outputs
```

## Vagueness Score

The vagueness score is calculated as:
```
Vagueness Score = (Count of Hedge Words) / (Total Words)
```

Hedge words include: may, might, could, possibly, occasionally, approximately, etc.

## Technologies Used

- BeautifulSoup4: Web scraping
- TextStat: Readability analysis
- Scikit-learn: Clustering and feature extraction
- Pandas: Data manipulation
- Matplotlib/Seaborn: Visualization

## Author

CS688 Web Mining Course Project

