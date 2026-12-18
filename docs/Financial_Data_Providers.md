> **AI Assistance Declaration:** I Claude to assist with completing the financial data provider descriptions and organizing their roles in the project.
> **Prompts used:** "Complete Financial_Data_Providers.md for StockMarketProject covering Alpha Vantage, Yahoo Finance (yfinance), and FRED, including verified data offered, reasons for consideration, and roles for historical stock OHLCV vs complementary economic data."
> I manually verified all AI-generated outputs by opening each provider's official website and documentation links to confirm they work and that the described data types are accurate.
> All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

# Financial Data Providers - StockMarketProject

## Purpose
Identify candidate providers of historical stock OHLCV data (Open, High, Low, Close, Volume) and complementary financial/economic datasets to support the Python stock-market data pipeline.

## 1. Alpha Vantage
- Website / docs: https://www.alphavantage.co/ , https://www.alphavantage.co/documentation/
- Data offered: Daily, weekly, and intraday stock OHLCV time series (`TIME_SERIES_DAILY`), adjusted close prices, forex, cryptocurrency, technical indicators, and select economic indicators via a REST JSON API.
- Reason / role: Stock OHLCV provider accessed directly via Python `requests` using a private API key. Used in Part 2 (`scripts/fetch_aapl_alpha.py`) for `TIME_SERIES_DAILY` retrieval of AAPL data.

## 2. Yahoo Finance (via yfinance)
- Website: https://finance.yahoo.com/ ; library: https://github.com/ranaroussi/yfinance
- Data offered: Historical daily OHLCV prices, Adjusted Close, trading volume, corporate actions, and multi-ticker downloads through the `yfinance` Python library without requiring an API key.
- Reason / role: Primary bulk stock OHLCV source. Used in Part 2 (`scripts/fetch_aapl_yfinance.py`) to save the one-month AAPL sample CSV, and planned in Part 5 (`scripts/fetch_five_tickers.py`) for collecting one year of daily data across five tickers.

## 3. FRED
- Website / docs: https://fred.stlouisfed.org/ , https://fred.stlouisfed.org/docs/api/fred/
- Data offered: Macroeconomic and economic time-series data (e.g., interest rates, inflation, GDP, unemployment) rather than individual company stock OHLCV.
- Reason / role: Complementary economic context only, not stock OHLCV. Not used in the initial five-ticker stock collection; noted as possible future support for macroeconomic analysis.

## Conclusion
Alpha Vantage and Yahoo Finance (yfinance) will be compared as the primary stock OHLCV providers because both supply historical daily price and volume data suited to this project and were tested in Part 2. FRED will also be included in the comparison as a complementary economic data provider to evaluate how contextual macro data could support future analysis.