# Cyberforum: Web Scraper with GitHub Actions

## What is it?
The project Cyberforum is a Python package that scrapes the public **CyberForum** members website and stores company information in a local SQLite database. It lets you track changes about companies like: company name, sector, number of permanent employees, year of foundation over time.

**Repository:** https://github.com/natmokval/Cyberforum_Mitgliedern  
**Target page:** https://www.cyberforum.de/mitglieder  

## What it does
- Fetches the members list from the CyberForum website
- Parses per-company details (name, sector, employees, foundation year)
- Saves a timestamped snapshot to SQLite for historical tracking
- Runs **daily** via **GitHub Actions** at **19:30 CEST**

## Tech stack
- **Python**: `requests`, `beautifulsoup4` (bs4)
- **SQLite** (built-in)
- **GitHub Actions** (scheduled workflow)

## Dependencies
- [requests](https://pypi.org/project/requests/)
- [beautifulsoup4](https://pypi.org/project/beautifulsoup4/)

# Install all dependencies:
```bash
pip install -r requirements.txt
```

## Database
- Local SQLite file cyberforum.db
- One table for company records with a timestamp (schema defined in create_table.py)

## Getting started
Create the database table (companies + timestamp schema):
```sh
python3 create_table.py
```
- Collect a new snapshot and insert it into SQLite:- 
```sh
python3 collect_data.py
```

## Automate with GitHub Actions:
- Fork/clone this repo into your own GitHub account.
- Keep the workflow file: `.github/workflows/github-actions-script.yml.`
- The action runs daily at 19:30 CEST and commits new snapshots to the repo.

## Notes

- Avoid excessive memory usage and requests. Check [GitHub Actions](https://docs.github.com/en/actions/reference/limits) limits and [size limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github#about-size-limits-on-github) on GitHub.
- For local dev, you can run the scripts manually; production usage is via the scheduled workflow.