# Quick Start Guide

## Installation (One-Time Setup)

1. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

2. **Verify setup:**
```bash
python verify_setup.py
```

## Running the Project

### Option 1: Run Everything at Once
```bash
python run_all.py
```

### Option 2: Run Step by Step

**Step 1: Scrape Privacy Policies**
```bash
python scraper.py
```

This will:
- Attempt to scrape policies from 15 tech companies
- Save them to `data/policies/`
- Use fallback files if scraping fails

**Step 2: Run Analysis**
```bash
python analysis.py
```

This will:
- Calculate vagueness scores
- Perform clustering
- Generate visualizations
- Save results to `results/`

## Output Files

After running the analysis, you'll find:

- **`results/vagueness_ranking.csv`** - Complete ranking with all metrics
- **`results/cluster_plot.png`** - 2D visualization of policy clusters
- **`data/policies/*.txt`** - Raw policy text files

## If Scraping Fails

If the scraper can't fetch a policy from a website:

1. Manually copy the privacy policy text from the company's website
2. Save it as plain text in `data/fallback/<company_name>.txt`
   - Example: `data/fallback/facebook.txt`
3. Re-run the scraper - it will automatically use the fallback file

## Generating Word Document

To create a Word document from the project report:

```bash
python generate_word_doc.py
```

This creates: `CS688_Privacy_Vagueness_Index_Project.docx`

## Troubleshooting

**Problem: "No policies found"**
- Solution: Run `scraper.py` first, or add fallback files

**Problem: "Module not found"**
- Solution: Run `pip install -r requirements.txt`

**Problem: Scraping fails for all companies**
- Solution: Check internet connection, or use fallback files

## Project Structure

```
privacy_vagueness_index/
├── scraper.py              # Web scraping
├── analysis.py             # Analysis and clustering
├── run_all.py              # Complete pipeline
├── verify_setup.py         # Setup verification
├── generate_word_doc.py    # Word document generator
├── requirements.txt        # Dependencies
├── project_report.md       # Full documentation
├── README.md              # Project overview
├── QUICKSTART.md          # This file
├── data/
│   ├── policies/          # Scraped policies
│   └── fallback/          # Manual fallback files
└── results/               # Analysis outputs
```

## Need Help?

Check `project_report.md` for detailed documentation and methodology.

