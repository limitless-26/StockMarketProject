> **AI Assistance Declaration:** I used {TOOL NAME} on {DATE} to assist with {SPECIFIC USE}.
> **Prompts used:** {INSERT FINAL PROMPT(S)}.
> I manually verified all AI-generated outputs by {VERIFICATION METHOD}.
> All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

# Selected Tickers - StockMarketProject

## Purpose
Select five U.S. companies for ~1 year of daily OHLCV collection via yfinance, to compare dataset quality and consistency.

| Ticker | Company Name | Stock Exchange |
|---|---|---|
| AAPL | Apple Inc. | Nasdaq |
| MSFT | Microsoft Corporation | Nasdaq |
| TSLA | Tesla, Inc. | Nasdaq |
| AMZN | Amazon.com, Inc. | Nasdaq |
| GOOG | Alphabet Inc. (Class C) | Nasdaq |

> VERIFY each company name/exchange against the exchange or Yahoo Finance before submitting.

## Selection rationale
- Publicly listed U.S. companies
- Long historical data availability
- Actively traded (liquid)
- Programmatically accessible through yfinance
- {YOUR OWN WORDS: suitability for comparing quality/consistency}

## Data specification
- Period: approximately 1 year, daily interval
- Fields: Date, Open, High, Low, Close, Volume
- Storage: one CSV per ticker in `data/raw/`: AAPL.csv, MSFT.csv, TSLA.csv, AMZN.csv, GOOG.csv
