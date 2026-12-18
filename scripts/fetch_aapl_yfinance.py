"""# AI Assistance Declaration: I used Claude to assist with writing and structuring the Python scripts for retrieving AAPL data from Alpha Vantage and Yahoo Finance (yfinance), handling JSON responses, flattening MultiIndex columns, and saving the cleaned dataset to CSV.
# Prompts used: "Complete the TODO functions in fetch_aapl_alpha.py to read the API key safely, query TIME_SERIES_DAILY for AAPL, and display the record count and 5 latest OHLCV rows" and "Complete fetch_aapl_yfinance.py to download 1 month of daily AAPL data, display first/last rows, flatten MultiIndex columns, and save to data/raw/aapl_sample.csv".
# I manually verified all AI-generated outputs by running both scripts in the VS Code terminal, confirming the Alpha Vantage API returned 100 records, verifying yfinance returned 22 records, and inspecting data/raw/aapl_sample.csv to confirm the 7 required columns and no extra index.
# All final work, including execution, calculations, and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission."""

from pathlib import Path
import pandas as pd
import yfinance as yf

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = PROJECT_ROOT / "data" / "raw" / "aapl_sample.csv"
COLUMNS = ["Date", "Open", "High", "Low", "Close", "Adj Close", "Volume"]

def download() -> pd.DataFrame:
    return yf.download(
        "AAPL",
        period="1mo",
        interval="1d",
        auto_adjust=False,
        progress=False,
    )

def flatten(df: pd.DataFrame) -> pd.DataFrame:
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df.reset_index()
    df = df[COLUMNS]
    return df

def main() -> None:
    try:
        raw = download()

        if raw.empty:
            print("No data returned for AAPL.")
            return

        # Step 2.4: inspect before saving
        print("First 5 rows:")
        print(raw.head(5))
        print("\nLast 5 rows:")
        print(raw.tail(5))
        print(f"\nTotal trading-day records: {len(raw)}")
        print(f"\nAvailable column names: {list(raw.columns)}")

        # Step 2.5: flatten, reorder, save
        clean = flatten(raw)
        OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        clean.to_csv(OUT_PATH, index=False)

        print(f"\nSaved file: {OUT_PATH}")
        print(f"Records saved: {len(clean)}")
        print("\nPreview of saved data:")
        print(clean.head())

    except Exception as e:
        print(f"Download or file-writing failed: {e}")

if __name__ == "__main__":
    main()