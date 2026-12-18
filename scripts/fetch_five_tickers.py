"""
AI Assistance Declaration: I used {TOOL NAME} on {DATE} to assist with {SPECIFIC USE}.
Prompts used: {INSERT FINAL PROMPT(S)}.
I manually verified all AI-generated outputs by {VERIFICATION METHOD, e.g. running the script and inspecting the real output}.
All final work, including calculations and scripting, was done by me. I take full responsibility for the
accuracy, originality, and completeness of this submission.
"""
# Steps 5.2 + 5.3 - five tickers, 1y daily, one CSV each in data/raw/ (SKELETON)
from pathlib import Path
import pandas as pd
import yfinance as yf

TICKERS = ["AAPL", "MSFT", "TSLA", "AMZN", "GOOG"]   # must match docs/Selected_Tickers.md
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
FIELDS = ["Date", "Open", "High", "Low", "Close", "Volume"]

def fetch_one(ticker: str) -> pd.DataFrame:
    # TODO: yf.download / Ticker.history with period="1y", interval="1d", auto_adjust=False
    # TODO: empty -> return empty DataFrame (caller prints message and continues)
    # TODO: flatten MultiIndex if present, reset_index, Date -> "%Y-%m-%d", keep FIELDS only
    raise NotImplementedError

def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for t in TICKERS:
        try:
            # TODO: fetch, skip if empty, to_csv(RAW_DIR / f"{t}.csv", index=False)
            # TODO: print path, first 5 rows, record count
            pass
        except Exception as exc:   # one ticker failing must not stop the rest
            print(f"[{t}] ERROR: {exc}")

if __name__ == "__main__":
    main()
