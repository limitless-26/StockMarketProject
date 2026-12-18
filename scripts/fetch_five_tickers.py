# AI Assistance Declaration: I used Claude to assist with completing the yfinance multi-ticker retrieval script.
# Prompts used: "Complete fetch_five_tickers.py to download 1 year of daily OHLCV data for AAPL, MSFT, TSLA, AMZN, GOOG via yfinance (period='1y', interval='1d', auto_adjust=False), print first 5 rows and record count per ticker, handle empty/failed tickers, and save data/raw/<TICKER>.csv with Date formatted YYYY-MM-DD, six required columns, and no index."
# I manually verified all AI-generated outputs by running the script in the VS Code terminal and inspecting the saved CSV files in data/raw/.
# All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.
from pathlib import Path
import pandas as pd
import yfinance as yf

TICKERS = ["AAPL", "MSFT", "TSLA", "AMZN", "GOOG"]
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
COLUMNS = ["Date", "Open", "High", "Low", "Close", "Volume"]


def fetch_ticker(ticker: str) -> pd.DataFrame:
    df = yf.download(
        ticker,
        period="1y",
        interval="1d",
        auto_adjust=False,
        progress=False,
    )

    if df.empty:
        return df

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()

    df = df[COLUMNS].copy()
    df["Date"] = pd.to_datetime(df["Date"]).dt.strftime("%Y-%m-%d")

    return df


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    for ticker in TICKERS:
        try:
            print(f"\n{'='*50}")
            print(f"Processing {ticker}...")
            print(f"{'='*50}")

            df = fetch_ticker(ticker)

            if df.empty:
                print(f"No data returned for {ticker}. Skipping.")
                continue

            print(f"\nFirst 5 rows for {ticker}:")
            print(df.head(5))
            print(f"\nTotal records retrieved for {ticker}: {len(df)}")

            out_path = RAW_DIR / f"{ticker}.csv"
            df.to_csv(out_path, index=False)

            print(f"\nSaved file: {out_path}")
            print(f"Records saved: {len(df)}")

        except Exception as e:
            print(f"Error processing {ticker}: {e}")
            continue


if __name__ == "__main__":
    main()