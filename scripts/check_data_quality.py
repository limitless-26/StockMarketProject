"""
AI Assistance Declaration: I used {TOOL NAME} on {DATE} to assist with {SPECIFIC USE}.
Prompts used: {INSERT FINAL PROMPT(S)}.
I manually verified all AI-generated outputs by {VERIFICATION METHOD, e.g. running the script and inspecting the real output}.
All final work, including calculations and scripting, was done by me. I take full responsibility for the
accuracy, originality, and completeness of this submission.
"""
# Step 5.4 - data quality inspection (SKELETON). Never modifies data/raw.
from pathlib import Path
import pandas as pd

TICKERS = ["AAPL", "MSFT", "TSLA", "AMZN", "GOOG"]
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
OUT_DIR = PROJECT_ROOT / "outputs"
REQUIRED = ["Date", "Open", "High", "Low", "Close", "Volume"]
SUMMARY_FIELDS = ["Ticker", "Status", "Records", "Missing_Values", "Invalid_Dates",
                  "Duplicate_Dates", "Gaps_Over_3_Days", "Invalid_OHLC_Rows", "Negative_Volume_Rows"]

def inspect(ticker: str) -> dict:
    # TODO: FILE MISSING / MISSING COLUMNS / ERROR statuses
    # TODO: pd.to_datetime(errors="coerce"); pd.to_numeric(errors="coerce") on OHLCV
    # TODO: per-column missing + total; invalid dates; duplicate dates (valid only)
    # TODO: sort, drop duplicate dates, diff().dt.days, count > 3 (flag only)
    # TODO: invalid OHLC (Low>High; Open/Close outside [Low,High]; any OHLC <= 0); negative volume
    # TODO: PASS if missing + duplicates + invalid OHLC + negative volume == 0 else REVIEW (gaps/invalid dates not added again)
    raise NotImplementedError

def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for t in TICKERS:
        rows.append(inspect(t))   # TODO: wrap so one failure does not stop others; print detailed results
    pd.DataFrame(rows, columns=SUMMARY_FIELDS).to_csv(OUT_DIR / "data_quality_summary.csv", index=False)

if __name__ == "__main__":
    main()
