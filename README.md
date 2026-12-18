> **AI Assistance Declaration:** I used Claude to assist with completing the project documentation, reviewing the folder structure, and organizing the data sourcing comparison.
> **Prompts used:** "Review this folder structure for a Python financial data project and suggest improvements while keeping required folder names fixed" and "Help organize the README sections covering overview, folder layout, tools, current progress, future work, and security."
> I manually verified all AI-generated outputs by checking the actual files, running commands in VS Code, and comparing the content against my project folders and terminal results.
> All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

# StockMarketProject

## Overview and objectives
Collect, organize, validate and analyse historical stock data with Python. OHLCV = Open, High, Low, Close, Volume. The project establishes a reproducible workflow for retrieving financial data from open sources, checking data integrity, and preparing datasets for downstream analysis.

## Data sources
- **Alpha Vantage** — Used for direct REST API retrieval of daily historical stock prices (`TIME_SERIES_DAILY`) using a private API key.
- **Yahoo Finance (yfinance)** — Used for downloading historical daily OHLCV data, adjusted close prices, and sample CSV generation.

## Folder layout
| Path | Purpose |
|---|---|
| `data/` (`raw/`) | Original downloaded datasets (e.g., `aapl_sample.csv` and future ticker CSVs) |
| `scripts/` | Retrieval and validation scripts (`fetch_aapl_alpha.py`, `fetch_aapl_yfinance.py`) |
| `notebooks/` | Jupyter notebooks (environment import test) |
| `outputs/` | Generated outputs, quality summaries, and reports |
| `docs/` | Project documentation (providers, comparison, ticker selection, sourcing strategy) |
| `evidence/` | Screenshots, terminal logs, and AI troubleshooting records |
| `.gitignore` | Excludes caches, venvs, credentials, editor files |
| `README.md` | This file |

## Technologies
Python 3.13, pandas, numpy, matplotlib, scikit-learn, yfinance, requests, JupyterLab, VS Code, Git/GitHub.

## Current progress
- [x] Environment set up (Python, VS Code, JupyterLab, required libraries installed and verified)
- [x] AAPL Alpha Vantage script (`scripts/fetch_aapl_alpha.py` completed and verified)
- [x] yfinance sample CSV (`data/raw/aapl_sample.csv` generated with 7 required columns)
- [ ] Repo created (update to `[x]` once pushed to GitHub)

## Future work (planned)
- Five-ticker collection (`AAPL`, `MSFT`, `TSLA`, `AMZN`, `GOOG`) for one year of daily OHLCV data
- Automated data quality and integrity validation (`check_data_quality.py`)
- Financial data provider comparison and AI-assisted sourcing strategy
- Final one-page validation report and analysis

## Security
API keys are never stored in the repository; use the `ALPHA_VANTAGE_API_KEY` environment variable or a prompt (`getpass`). `.env` and key files are git-ignored. Never commit credentials, tokens, or private local configuration.