> **AI Assistance Declaration:** I used Claude to assist with completing the ticker selection document.
> **Prompts used:** "Complete Selected_Tickers.md for StockMarketProject listing five U.S. companies (AAPL, MSFT, TSLA, AMZN, GOOG) with company names, stock exchanges, selection rationale, data specification, and storage paths."
> I manually verified all AI-generated outputs by checking each company's listing exchange against Yahoo Finance before saving the file.
> All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

# Selected Tickers - StockMarketProject

## Purpose
Select five U.S. companies for approximately 1 year of daily OHLCV collection via `yfinance` to compare dataset quality and consistency.

| Ticker | Company Name | Stock Exchange |
|---|---|---|
| AAPL | Apple Inc. | Nasdaq |
| MSFT | Microsoft Corporation | Nasdaq |
| TSLA | Tesla, Inc. | Nasdaq |
| AMZN | Amazon.com, Inc. | Nasdaq |
| GOOG | Alphabet Inc. (Class C) | Nasdaq |

## Selection rationale
- Publicly listed U.S. companies with long historical data availability
- Actively traded (high liquidity) so daily volume records are consistent
- Programmatically accessible through `yfinance` for reproducible downloads
- All five are large-cap technology/consumer/automotive companies, making them well suited for comparing dataset quality, row completeness, and OHLCV consistency across different stocks over the same one-year period

## Data specification
- **Period:** approximately 1 year, daily interval (`period="1y"`, `interval="1d"`, `auto_adjust=False`)
- **Fields:** Date, Open, High, Low, Close, Volume
- **Storage:** one CSV per ticker in `data/raw/`: `AAPL.csv`, `MSFT.csv`, `TSLA.csv`, `AMZN.csv`, `GOOG.csv`