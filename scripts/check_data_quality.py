"""
AI Assistance Declaration: I used Claude to assist with completing the pandas data quality inspection script.
Prompts used: "Complete check_data_quality.py to inspect the five ticker CSV files in data/raw/ for required columns, missing values, invalid/duplicate dates, calendar gaps over 3 days, invalid OHLCV rows, negative volume, PASS/REVIEW status logic, and save outputs/data_quality_summary.csv without modifying raw data."
I manually verified all AI-generated outputs by running the script in the VS Code terminal, checking the terminal output for all five tickers, and inspecting outputs/data_quality_summary.csv.
All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.
"""
# Step 5.4 - data quality inspection. Never modifies data/raw.
from pathlib import Path
import pandas as pd

TICKERS = ["AAPL", "MSFT", "TSLA", "AMZN", "GOOG"]
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
OUT_DIR = PROJECT_ROOT / "outputs"
REQUIRED = ["Date", "Open", "High", "Low", "Close", "Volume"]
SUMMARY_FIELDS = [
    "Ticker", "Status", "Records", "Missing_Values", "Invalid_Dates",
    "Duplicate_Dates", "Gaps_Over_3_Days", "Invalid_OHLC_Rows", "Negative_Volume_Rows"
]


def inspect(ticker: str) -> dict:
    path = RAW_DIR / f"{ticker}.csv"
    if not path.exists():
        print(f"{ticker}: FILE MISSING ({path})")
        return {f: 0 for f in SUMMARY_FIELDS[2:]} | {"Ticker": ticker, "Status": "FILE MISSING"}

    try:
        df = pd.read_csv(path)
    except Exception as e:
        print(f"{ticker}: ERROR reading file - {e}")
        return {f: 0 for f in SUMMARY_FIELDS[2:]} | {"Ticker": ticker, "Status": "ERROR"}

    missing_cols = [c for c in REQUIRED if c not in df.columns]
    if missing_cols:
        print(f"{ticker}: MISSING COLUMNS {missing_cols}")
        return {f: 0 for f in SUMMARY_FIELDS[2:]} | {"Ticker": ticker, "Status": "MISSING COLUMNS"}

    # Keep a clean copy with required columns
    df = df[REQUIRED].copy()

    # Convert types
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    for col in ["Open", "High", "Low", "Close", "Volume"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    records = len(df)

    # Missing values (includes invalid dates and non-numeric conversions)
    missing_total = int(df.isna().sum().sum())
    invalid_dates = int(df["Date"].isna().sum())

    # Valid dates only
    valid_df = df[df["Date"].notna()].copy()

    # Duplicate valid dates
    duplicate_dates = int(valid_df["Date"].duplicated().sum())

    # Calendar gaps > 3 days (flag only)
    unique_dates = valid_df["Date"].drop_duplicates().sort_values()
    gaps_over_3 = int((unique_dates.diff().dt.days > 3).sum())

    # Invalid OHLC rows: Low > High, Open/Close outside [Low, High], any OHLC <= 0
    ohlc_cols = ["Open", "High", "Low", "Close"]
    invalid_ohlc = valid_df[
        (valid_df["Low"] > valid_df["High"]) |
        (valid_df["Open"] < valid_df["Low"]) | (valid_df["Open"] > valid_df["High"]) |
        (valid_df["Close"] < valid_df["Low"]) | (valid_df["Close"] > valid_df["High"]) |
        (valid_df[ohlc_cols] <= 0).any(axis=1)
    ]
    invalid_ohlc_rows = int(len(invalid_ohlc))

    # Negative volume
    negative_volume = int((valid_df["Volume"] < 0).sum())

    # PASS only if missing + duplicates + invalid OHLC + negative volume == 0
    # (invalid dates are already inside missing_total so not added again; gaps do not affect status)
    base_issues = missing_total + duplicate_dates + invalid_ohlc_rows + negative_volume
    status = "PASS" if base_issues == 0 else "REVIEW"

    print(f"{ticker}: {status} | Records={records} | Missing={missing_total} | "
          f"InvalidDates={invalid_dates} | DupDates={duplicate_dates} | "
          f"Gaps>3d={gaps_over_3} | InvalidOHLC={invalid_ohlc_rows} | NegVol={negative_volume}")

    return {
        "Ticker": ticker,
        "Status": status,
        "Records": records,
        "Missing_Values": missing_total,
        "Invalid_Dates": invalid_dates,
        "Duplicate_Dates": duplicate_dates,
        "Gaps_Over_3_Days": gaps_over_3,
        "Invalid_OHLC_Rows": invalid_ohlc_rows,
        "Negative_Volume_Rows": negative_volume,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for t in TICKERS:
        try:
            rows.append(inspect(t))
        except Exception as e:
            print(f"{t}: ERROR - {e}")
            rows.append({f: 0 for f in SUMMARY_FIELDS[2:]} | {"Ticker": t, "Status": "ERROR"})

    summary = pd.DataFrame(rows, columns=SUMMARY_FIELDS)
    out_path = OUT_DIR / "data_quality_summary.csv"
    summary.to_csv(out_path, index=False)
    print(f"\nSaved quality summary to: {out_path}")


if __name__ == "__main__":
    main()