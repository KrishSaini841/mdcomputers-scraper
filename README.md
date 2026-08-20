# MDComputers Scraper

A Python script that searches [mdcomputers.in](https://mdcomputers.in) for a given product term and extracts the product name, price, and link for each result.

## Requirements

- Python 3.8+
- `requests`
- `beautifulsoup4`

`urllib.parse` and `json` are part of Python's standard library and need no separate install.

## Installation

```bash
pip install requests beautifulsoup4
```

## Usage

Edit the `search_query` variable at the bottom of `scrape.py`, then run:

```bash
python scrape.py
```

Output is printed as JSON, e.g.:

```json
[
    {
        "Company/Product Name": "WD Elements 1TB External Hard Drive",
        "Price": "₹3,499",
        "Product Link": "https://mdcomputers.in/..."
    }
]
```

## Known Issue

As of August 2026, this script returns **no results**. MDComputers now loads its search results client-side after the initial page load, rather than including them in the raw HTML response. Since `requests` + `BeautifulSoup` only see the HTML the server sends before any JavaScript runs, the product grid is never present in what the script downloads — even though it's visible in a normal browser.

This is being investigated. The likely fixes are either:
1. Finding and calling the underlying data endpoint the page's JavaScript uses to fetch results, or
2. Rendering the page with a headless browser (e.g. Playwright) before parsing.

## Project Structure

```
scraper/
├── scrape.py    # main scraper
├── debug.py     # saves raw HTML response to debug_output.html for inspection
└── README.md
```
