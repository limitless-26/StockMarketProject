> **AI Assistance Declaration:** I used Claude to assist with reviewing additional data integrity checks for the collected stock datasets.
> **Prompts used:** "Based on my five ticker CSVs (AAPL, MSFT, TSLA, AMZN, GOOG) with 1 year of daily yfinance OHLCV data and my completed check_data_quality.py inspection, recommend additional sanity checks in a table with columns Sanity Check, Purpose, Implementation Suggestion, and Priority. Distinguish weekends/holidays from genuinely missing trading days."
> I manually verified all AI-generated outputs by comparing the recommendations against my actual data_quality_summary.csv results and distinguishing proposed checks from checks I actually ran.
> All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

# AI Data Integrity Review

- **Project:** StockMarketProject
- **AI Tool Used:** Claude
- **Date:** December 18, 2026
- **Source:** yfinance (`period="1y"`, `interval="1d"`, `auto_adjust=False`)
- **Tickers:** AAPL, MSFT, TSLA, AMZN, GOOG
- **Storage:** One CSV per ticker in `data/raw/<TICKER>.csv`

## Context Provided to AI
Each of the 5 CSV files contains 251 daily records with columns `Date, Open, High, Low, Close, Volume`. The completed `scripts/check_data_quality.py` inspection returned **PASS** for all five tickers with:
- 0 missing values
- 0 invalid dates
- 0 duplicate dates
- 0 invalid OHLC rows
- 0 negative volume rows
- 7 calendar gaps greater than 3 days per ticker (kept as flags only)

## Proposed Additional Sanity Checks (AI Recommendations)

| Sanity Check | Purpose | Implementation Suggestion | Priority |
|---|---|---|---|
| **Trading-calendar alignment** | Distinguish normal weekends/market holidays from genuinely missing trading days | Compare dates against an official exchange calendar (e.g., NYSE via `pandas_market_calendars`) and flag trading days absent from the CSV | High |
| **Exact zero-volume check** | Detect non-trading or stale rows where OHLC is present but volume is 0 | Count rows where `Volume == 0` on valid trading dates | Medium |
| **Stale/constant price check** | Flag consecutive days where Open = High = Low = Close (possible data freeze) | Check `df[['Open','High','Low','Close']].nunique(axis=1) == 1` across consecutive rows | Medium |
| **Extreme return / outlier check** | Detect suspicious single-day price jumps | Compute daily percentage change in Close and flag jumps exceeding a threshold (e.g., > 20%) for manual review | Medium |
| **Cross-source AAPL check** | Compare overlapping AAPL data between Alpha Vantage and yfinance | Match dates from both sources and compare Open/High/Low/Close/Volume differences | Medium |
| **Row count vs expected trading year** | Confirm ~251 trading days is reasonable for a 1-year window | Check count against expected ~250–252 trading days per year | Low |
| **Timezone/date continuity** | Ensure dates are strictly increasing and formatted consistently | Verify `Date` is sorted ascending and matches `YYYY-MM-DD` | Low |

## Distinguishing Weekends/Holidays from Missing Trading Days
- Weekends and U.S. market holidays naturally produce calendar gaps > 3 days (e.g., Thanksgiving, Christmas, New Year). These are **flags for review**, not proof of missing trading sessions.
- A genuine missing trading day can only be confirmed by comparing the CSV dates against an official exchange trading calendar (e.g., NYSE calendar). **This calendar comparison has been proposed as a follow-up check and has not yet been executed.**

## My Evaluation of the AI Response
- **Completed checks (actually run in Step 5.4):** required columns, missing values, invalid dates, duplicate dates, invalid OHLC rows, negative volume, calendar gaps > 3 days (as flags only).
- **Proposed checks (NOT yet run — listed as recommendations only):** trading-calendar alignment against NYSE holidays, exact zero-volume row count, stale constant-price check, extreme return outliers, cross-source AAPL comparison, and row-count reasonableness.
- **Priority assessment:** The **trading-calendar alignment** check is the most valuable follow-up because it directly separates normal holidays from genuinely missing trading sessions. The **cross-source AAPL comparison** is useful to note differences between Alpha Vantage and yfinance. The remaining checks are useful refinements for later analysis stages.
- **Limitations:** The AI can suggest check logic, but it cannot confirm that the datasets passed any unexecuted check. All five tickers passed only the basic implemented checks in Step 5.4; no reliability or accuracy guarantees are claimed beyond those results.