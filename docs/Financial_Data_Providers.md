> **AI Assistance Declaration:** I used {TOOL NAME} on {DATE} to assist with {SPECIFIC USE}.
> **Prompts used:** {INSERT FINAL PROMPT(S)}.
> I manually verified all AI-generated outputs by {VERIFICATION METHOD}.
> All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

# Financial Data Providers - StockMarketProject

## Purpose
{1-2 sentences: identify candidate sources of historical stock OHLCV data and complementary data.}

## 1. Alpha Vantage
- Website / docs: https://www.alphavantage.co/ , https://www.alphavantage.co/documentation/
- Data offered: {VERIFY in docs}
- Reason / role: {OHLCV? complementary?}  Used in Part 2 (TIME_SERIES_DAILY).

## 2. Yahoo Finance (via yfinance)
- Website: https://finance.yahoo.com/ ; library: https://github.com/ranaroussi/yfinance
- Data offered: {VERIFY}
- Reason / role: {primary bulk source?}  Used in Parts 2 and 5.

## 3. FRED
- Website / docs: https://fred.stlouisfed.org/ , https://fred.stlouisfed.org/docs/api/fred/
- Data offered: {VERIFY - macroeconomic series}
- Reason / role: {complementary, not stock OHLCV}

## Conclusion
{Which providers you will compare and why.}
