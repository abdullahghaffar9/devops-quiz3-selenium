# Selenium News Scraper API

This repository contains a FastAPI service that uses Selenium and headless Google Chrome to search the Such TV website for a keyword and return the first matching article URL and a short text summary.

## Functionality

- Accepts a search keyword through a FastAPI query parameter
- Launches Selenium with Chrome in headless mode
- Searches the configured news source
- Opens the first matching article
- Extracts article paragraphs
- Returns the source URL and a shortened summary

## Run with Docker

```bash
docker build -t selenium-news-api .
docker run --rm -p 7000:7000 selenium-news-api
```

Open `http://localhost:7000/docs` for the interactive API documentation.

## Example Request

```text
http://localhost:7000/get?keyword=Pakistan
```

## API Response

The `/get` endpoint returns:

- `registration` - repository student identifier
- `newssource` - scraped publication
- `keyword` - requested search term
- `url` - first matching article
- `summary` - short extracted summary

## Local Requirements

- Python 3.10+
- Google Chrome
- ChromeDriver compatible with the installed Chrome version
- Selenium, FastAPI, and Uvicorn

Install dependencies and run the service locally:

```bash
python -m pip install selenium fastapi uvicorn
uvicorn main:app --host 0.0.0.0 --port 7000
```
