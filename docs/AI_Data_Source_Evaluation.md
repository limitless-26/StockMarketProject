> **AI Assistance Declaration:** I used ChatGPT on December 18, 2026 to assist with evaluating the financial data providers and structuring this evaluation report.
> **Prompts used:** "Using my comparison of Alpha Vantage, Yahoo Finance (yfinance), and FRED, assess each provider on data types, coverage, update frequency, licensing, reliability, accessibility, and suitability for a Python historical stock OHLCV project. Provide strengths, limitations, and a suggested role, and distinguish documented capabilities, observed results, and assumptions."
> I manually verified all AI-generated outputs by comparing the recommendations against the official provider documentation and my actual Part 2 API tests in VS Code.
> All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

# AI Data Source Evaluation
- **Project:** StockMarketProject
- **AI tool used:** Claude
- **Evaluation date:** December 18, 2026

## Purpose
Use AI as a reviewer to evaluate Alpha Vantage, Yahoo Finance (`yfinance`), and FRED against seven criteria (data types, coverage, update frequency, licensing, reliability, accessibility, and suitability) for collecting historical daily stock OHLCV data in Python, then select and justify primary and supplementary sources.

## My prompt (actual)
> "I am building a Python stock-market project that needs historical daily OHLCV data for five U.S. tickers (AAPL, MSFT, TSLA, AMZN, GOOG) for one year. In Part 2, I tested Alpha Vantage (`TIME_SERIES_DAILY`) and got 100 daily AAPL records via a private API key, and I tested `yfinance` (`period="1mo"`, `interval="1d"`, `auto_adjust=False`) and got 22 daily AAPL records saved to CSV. Compare Alpha Vantage, Yahoo Finance (yfinance), and FRED on data types, coverage, update frequency, licensing, reliability, accessibility, and suitability. Give strengths, limitations, and a suggested role for each, and clearly separate documented capabilities, observed results from my tests, and assumptions that still need testing."

## Evaluation results
| Provider | Data types | Coverage | Update freq. | Licensing | Reliability | Accessibility | Suitability | Strengths | Limitations | Suggested role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Alpha Vantage** | Daily/weekly/intraday stock OHLCV, adjusted prices, indicators, FX, crypto, select economic series | U.S. and global equities, FX, crypto | Daily after close (intraday on higher tiers) | Free tier with API key and rate limits; subject to Alpha Vantage Terms | Documented REST API; observed successful AAPL daily retrieval in Part 2 (100 records); no uptime guarantee | Requires API key; simple `requests` JSON access; free-tier rate limits (`Note`/`Information` messages) | High for direct API retrieval and small-batch OHLCV | Official documented REST API; clean JSON; works with `requests`; predictable OHLCV fields | Free-tier rate limits; key must be kept private; finite daily history on free plan | Primary direct-API stock OHLCV source / cross-check |
| **Yahoo Finance (`yfinance`)** | Historical daily OHLCV, Adjusted Close, Volume, splits/dividends, multi-ticker | Broad global equities, ETFs, indices | Daily market data | `yfinance` is an unofficial open-source library; Yahoo data subject to Yahoo Terms of Service | Observed successful 1-month AAPL download in Part 2 (22 records); unofficial library may change without notice | No API key needed; easy Python installation; bulk multi-ticker download | High for bulk historical stock collection | Fast multi-ticker collection; no API key; includes Adjusted Close | Unofficial library; not an official Yahoo API; potential breaking changes or temporary outages | Primary bulk stock OHLCV source (Parts 2 and 5) |
| **FRED** | Macroeconomic time series (interest rates, inflation, GDP, unemployment) | U.S. and select international macroeconomic series | Per release schedule (daily/monthly/quarterly) | Free public access under FRED Terms of Use; attribution and series notices apply | Documented official Federal Reserve Bank of St. Louis service; not tested in Part 2 | Requires API key for programmatic access; well-documented API | Low for stock OHLCV; high for economic context | Authoritative macroeconomic data; stable official source | Does not provide individual company stock OHLCV data | Supplementary macroeconomic context only (future work) |

## Reliability considerations
- **Documented capability:** Alpha Vantage documents `TIME_SERIES_DAILY`; `yfinance` documents historical OHLCV downloads; FRED documents macroeconomic time series.
- **Observed in Part 2:** Alpha Vantage returned 100 daily AAPL records; `yfinance` returned 22 daily AAPL records for a 1-month period and saved 7 required columns to `data/raw/aapl_sample.csv`. These are single-run counts, not measured reliability or uptime metrics.
- **Assumptions needing testing:** Long-run stability, rate-limit behavior across 5 tickers, and consistency between Alpha Vantage and `yfinance` prices have not yet been measured; they will be checked during Part 5 collection and validation. No uptime or accuracy guarantees are claimed.

## Recommended source roles
1. **Yahoo Finance (`yfinance`):** Primary bulk source for one-year daily OHLCV collection across the five tickers (`AAPL, MSFT, TSLA, AMZN, GOOG`) in Part 5.
2. **Alpha Vantage:** Direct-API source and verification/cross-check point for AAPL (and as a documented alternative if `yfinance` fails).
3. **FRED:** Supplementary macroeconomic context for future work only (not stock OHLCV).

## My final decision (recommendations accepted/rejected and why)
- **Accepted:** Use `yfinance` as the primary bulk collector for Part 5 because it was easy to run in Part 2 and supports multi-ticker daily downloads without a key.
- **Accepted:** Keep Alpha Vantage as the direct-API script and cross-check source because it demonstrates authenticated REST access and returned valid OHLCV records in Part 2.
- **Accepted:** Exclude FRED from the initial stock collection because it does not supply stock OHLCV data; keep it only as a future macroeconomic reference.
- **Rejected/Deferred:** Additional AI-suggested sources or alternative datasets were deferred because the assignment's Part 5 only requires five U.S. tickers from Yahoo Finance and the existing Part 2 sources are sufficient and tested.

## Conclusion
The evaluation supports a two-source stock OHLCV strategy (`yfinance` for bulk collection, Alpha Vantage for direct-API retrieval/verification) with FRED retained only as future economic context. This aligns with the work already completed in Part 2 and the planned Part 5 pipeline.

## References
- Alpha Vantage Documentation: https://www.alphavantage.co/documentation/
- Alpha Vantage Terms of Service: https://www.alphavantage.co/terms_of_service/
- yfinance Repository: https://github.com/ranaroussi/yfinance
- Yahoo Finance: https://finance.yahoo.com/
- Yahoo Terms of Service: https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html
- FRED Website: https://fred.stlouisfed.org/
- FRED API Documentation: https://fred.stlouisfed.org/docs/api/fred/
- FRED Terms of Use: https://fred.stlouisfed.org/legal/