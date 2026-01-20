# Fallback Policy Files

If the scraper fails to fetch a privacy policy directly from a website, you can manually copy the policy text here.

## File Naming Convention

Files should be named: `<company_name>.txt` (lowercase, with underscores)

Examples:
- `google.txt`
- `facebook.txt`
- `amazon.txt`
- `microsoft.txt`

## How to Add a Fallback File

1. Copy the privacy policy text from the company's website
2. Save it as plain text (`.txt` file)
3. Name it according to the company (see naming convention above)
4. Place it in this directory (`data/fallback/`)

## File Format

- Plain text only (no HTML, no formatting)
- UTF-8 encoding
- Should contain the full privacy policy text
- Minimum 500 characters recommended

The scraper will automatically use these files if direct scraping fails.

