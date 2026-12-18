> **AI Assistance Declaration:** I used Claude to assist with structuring and completing the financial data provider comparison.
> **Prompts used:** "Complete Financial_Data_Comparison.md for StockMarketProject comparing Alpha Vantage, Yahoo Finance (yfinance), and FRED across Data Types, Coverage, Update Frequency, and Licensing, noting that yfinance is an unofficial library and including preliminary findings, conclusion, and references."
> I manually verified all AI-generated outputs by reading the providers' official documentation and terms pages and cross-checking against my Part 2 Alpha Vantage and yfinance tests.
> All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

# Financial Data Comparison
**Project:** StockMarketProject

## Purpose
Compare Alpha Vantage, Yahoo Finance (via `yfinance`), and FRED on consistent criteria (Data Types, Coverage, Update Frequency, and Licensing) to evaluate their suitability for historical stock OHLCV data collection in Python.

| Provider | Data Types | Coverage | Update Frequency | Licensing |
|---|---|---|---|---|
| Alpha Vantage | Daily, weekly, and intraday stock OHLCV (`TIME_SERIES_DAILY`), adjusted close, forex, crypto, technical indicators, and select economic indicators via JSON REST API | U.S. and global equities (including AAPL), forex, and crypto; historical daily series available depending on endpoint/plan | Daily updates after market close; intraday frequencies on higher tiers | Free tier with API key and rate limits; usage, attribution, and redistribution governed by Alpha Vantage Terms of Service |
| Yahoo Finance (yfinance) | Historical daily OHLCV, Adjusted Close, Volume, dividends/splits, and multi-ticker downloads | Broad U.S. and international listed equities, ETFs, and indices | Daily market data updated regularly through Yahoo Finance | `yfinance` is an unofficial open-source Python library (not affiliated with Yahoo); underlying Yahoo Finance data is subject to Yahoo Terms of Service and intended for personal/research use |
| FRED | Macroeconomic and economic time-series data (interest rates, inflation, GDP, unemployment) | U.S. and select international macroeconomic series | Varies by underlying release schedule (daily, monthly, quarterly) | Free public access via FRED API/website under Federal Reserve Bank of St. Louis Terms of Use; attribution required and series-specific notices may apply |

## Preliminary findings
- **Alpha Vantage** and **Yahoo Finance (`yfinance`)** both supply the historical stock OHLCV data required by this project. In Part 2 testing, Alpha Vantage returned 100 daily records for AAPL via REST API, and `yfinance` returned 22 recent daily records for the one-month sample. These are observed retrieval counts from a single test, not measured reliability claims.
- **Alpha Vantage** requires a private API key and enforces free-plan rate limits, so requests must handle `Note`/`Information` responses gracefully.
- **Yahoo Finance (`yfinance`)** is convenient for bulk collection (Parts 2 and 5) without an API key, but it is an unofficial library and may change without notice.
- **FRED** does not provide individual company stock OHLCV; it is suitable only as complementary macroeconomic context for future work.

## Conclusion
Alpha Vantage and Yahoo Finance (`yfinance`) are the two primary stock OHLCV providers for StockMarketProject, while FRED is noted as a supplementary economic data source for future analysis. Raw data should be kept in `data/raw/` with source provenance recorded.

## References
- Alpha Vantage Documentation: https://www.alphavantage.co/documentation/
- Alpha Vantage Terms of Service: https://www.alphavantage.co/terms_of_service/
- Yahoo Finance: https://finance.yahoo.com/
- yfinance Repository/Documentation: https://github.com/ranaroussi/yfinance
- Yahoo Terms of Service: https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html
- FRED Website: https://fred.stlouisfed.org/
- FRED API Documentation: https://fred.stlouisfed.org/docs/api/fred/
- FRED Terms of Use: https://fred.stlouisfed.org/legal/