> **AI Assistance Declaration:** I used Claude to assist with organizing the Sourcing Strategy Document text based on my verified provider comparison and AI evaluation.
> **Prompts used:** "Organize my verified provider comparison, AI evaluation, and planned quality checks into the required sections for SSD.pdf, keeping decisions consistent with my Markdown docs and labeling unperformed steps as planned."
> I manually verified all AI-generated outputs by comparing the draft section-by-section against my `Financial_Data_Providers.md`, `Financial_Data_Comparison.md`, and `AI_Data_Source_Evaluation.md` files, and confirming that all future checks are labeled as planned.
> All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

# Sourcing Strategy Document
**Project:** StockMarketProject  
**Objective:** Collect, store, validate, and prepare historical financial OHLCV (Open, High, Low, Close, Volume) data in Python for future stock-market analysis.

---

## 1. Project and Objective
StockMarketProject is a Python-based financial data project designed to retrieve historical stock-market OHLCV data, store raw datasets reproducibly, apply data integrity checks, and prepare clean data for downstream analysis. The initial retrieval pipeline focuses on Apple Inc. (AAPL) as a validation sample, followed by a planned five-ticker collection (`AAPL`, `MSFT`, `TSLA`, `AMZN`, `GOOG`).

---

## 2. Financial Data Provider Comparison
The following providers were evaluated using consistent categories (Data Types, Coverage, Update Frequency, and Licensing) as documented in `docs/Financial_Data_Comparison.md`:

| Provider | Data Types | Coverage | Update Frequency | Licensing |
|---|---|---|---|---|
| **Alpha Vantage** | Daily/weekly/intraday stock OHLCV (`TIME_SERIES_DAILY`), adjusted close, FX, crypto, technical indicators, economic indicators | Global equities (including U.S. stocks), FX, crypto | Daily after market close; intraday on higher tiers | Free tier with API key and rate limits; subject to Alpha Vantage Terms of Service |
| **Yahoo Finance (`yfinance`)** | Historical daily OHLCV, Adjusted Close, Volume, splits/dividends, multi-ticker downloads | Broad U.S. and international equities, ETFs, indices | Daily market data updated regularly | `yfinance` is an unofficial open-source library; Yahoo Finance data subject to Yahoo Terms of Service |
| **FRED** | Macroeconomic series (interest rates, inflation, GDP, unemployment) | U.S. and select international macroeconomic series | Varies by series release schedule | Free public access under FRED Terms of Use; attribution required |

**Summary of findings:** Alpha Vantage and Yahoo Finance (`yfinance`) supply the historical stock OHLCV data needed for this project. FRED does not provide individual company stock OHLCV and is evaluated only as a potential supplementary macroeconomic context source.

---

## 3. AI Evaluation Summary and Source Recommendations
As recorded in `docs/AI_Data_Source_Evaluation.md`, AI was used as a reviewer to evaluate the providers across data types, coverage, update frequency, licensing, reliability, accessibility, and suitability, supported by my actual Part 2 tests (Alpha Vantage returned 100 daily AAPL records; `yfinance` returned 22 daily AAPL records saved to `data/raw/aapl_sample.csv`).

**Recommended source roles:**
- **Primary bulk source:** Yahoo Finance (`yfinance`) for one-year daily OHLCV collection across the five selected tickers in Part 5.
- **Direct-API / verification source:** Alpha Vantage (`TIME_SERIES_DAILY`) for AAPL retrieval and cross-checking.
- **Supplementary future context:** FRED for macroeconomic indicators only (not stock OHLCV).

---

## 4. Data Collection and Quality Strategy
- **Initial retrieval (completed in Part 2):** Daily AAPL data retrieved from Alpha Vantage via `scripts/fetch_aapl_alpha.py` using a private API key, and one month of daily AAPL data retrieved via `scripts/fetch_aapl_yfinance.py` and saved to `data/raw/aapl_sample.csv`.
- **Planned multi-ticker collection (Part 5):** One year of daily OHLCV data (`period="1y"`, `interval="1d"`, `auto_adjust=False`) for `AAPL`, `MSFT`, `TSLA`, `AMZN`, and `GOOG`, saved separately as `data/raw/<TICKER>.csv`.
- **Storage separation:** All original downloaded files remain untouched in `data/raw/`. Cleaned or processed data will be stored separately in `data/processed/` (planned).
- **Planned validation script:** `scripts/check_data_quality.py` will inspect the saved CSVs and write a summary to `outputs/data_quality_summary.csv`.

---

## 5. Planned Quality Checks (Plans)
The following integrity checks are planned for the next stage (not yet executed on the five-ticker datasets):
- **Missing values:** Check all required columns (`Date, Open, High, Low, Close, Volume`) for missing or non-numeric values.
- **Duplicate dates:** Detect duplicate trading dates per ticker.
- **Inconsistent OHLCV rows:** Flag rows where Low exceeds High, Open or Close lies outside the Low–High range, prices are zero or negative, or Volume is negative.
- **Calendar gaps:** Flag date gaps greater than three calendar days separately for review (distinguishing normal weekends/holidays from potential missing trading days).
- **Cross-source differences:** Compare overlapping AAPL records between Alpha Vantage and `yfinance` to note any price/volume differences and document them rather than assuming equality.

---

## 6. Credentials, Usage Terms, and Rate-Limit Handling
- **API credentials:** The Alpha Vantage API key is never hard-coded in scripts or committed to Git. It is supplied at runtime via the `ALPHA_VANTAGE_API_KEY` environment variable or a hidden `getpass` prompt. `.env`, key files, and credential files are excluded via `.gitignore`.
- **Provider terms:** Data usage follows each provider's terms (Alpha Vantage Terms of Service, Yahoo Terms of Service for `yfinance` data, and FRED Terms of Use). Data is used for academic/analytical purposes without redistribution claims.
- **Rate limits:** Alpha Vantage free-tier limits produce `Note` or `Information` responses; the script handles these messages and retries after waiting rather than fabricating data. Bulk downloads via `yfinance` are performed with `progress=False` and error handling per ticker.

---

## 7. Conclusion
This sourcing strategy uses Yahoo Finance (`yfinance`) as the primary historical stock OHLCV collector for the five-ticker pipeline and Alpha Vantage as the direct-API retrieval and verification source, while retaining FRED only as a future macroeconomic reference. All raw data will remain preserved in `data/raw/`, and planned integrity checks will validate completeness and consistency before any downstream analysis claims are made.

---

## 8. References
- Alpha Vantage Documentation: https://www.alphavantage.co/documentation/
- Alpha Vantage Terms of Service: https://www.alphavantage.co/terms_of_service/
- yfinance Repository: https://github.com/ranaroussi/yfinance
- Yahoo Finance: https://finance.yahoo.com/
- Yahoo Terms of Service: https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html
- FRED Website: https://fred.stlouisfed.org/
- FRED API Documentation: https://fred.stlouisfed.org/docs/api/fred/
- FRED Terms of Use: https://fred.stlouisfed.org/legal/