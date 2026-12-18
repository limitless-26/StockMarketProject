"""# AI Assistance Declaration: I used Claude to assist with writing and structuring the Python scripts for retrieving AAPL data from Alpha Vantage and Yahoo Finance (yfinance), handling JSON responses, flattening MultiIndex columns, and saving the cleaned dataset to CSV.
# Prompts used: "Complete the TODO functions in fetch_aapl_alpha.py to read the API key safely, query TIME_SERIES_DAILY for AAPL, and display the record count and 5 latest OHLCV rows" and "Complete fetch_aapl_yfinance.py to download 1 month of daily AAPL data, display first/last rows, flatten MultiIndex columns, and save to data/raw/aapl_sample.csv".
# I manually verified all AI-generated outputs by running both scripts in the VS Code terminal, confirming the Alpha Vantage API returned 100 records, verifying yfinance returned 22 records, and inspecting data/raw/aapl_sample.csv to confirm the 7 required columns and no extra index.
# All final work, including execution, calculations, and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission."""

import os
import getpass
import requests

URL = "https://www.alphavantage.co/query"
SYMBOL = "AAPL"

def get_api_key() -> str:
    key = os.environ.get("ALPHA_VANTAGE_API_KEY")
    if not key:
        key = getpass.getpass("Enter your Alpha Vantage API key: ")
    return key

def fetch_daily(api_key: str) -> dict:
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": SYMBOL,
        "apikey": api_key,
    }
    response = requests.get(URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()

def show_result(data: dict) -> None:
    if "Time Series (Daily)" in data:
        series = data["Time Series (Daily)"]
        print(f"Success! Retrieved daily data for {SYMBOL}.")
        print(f"Total trading-day records: {len(series)}")

        recent_dates = sorted(series.keys(), reverse=True)[:5]
        print("\n5 most recent trading days:")
        for date in recent_dates:
            row = series[date]
            print(
                f"{date} | Open: {row['1. open']} | High: {row['2. high']} | "
                f"Low: {row['3. low']} | Close: {row['4. close']} | Volume: {row['5. volume']}"
            )
    elif "Note" in data:
        print(f"API Note: {data['Note']}")
    elif "Information" in data:
        print(f"API Information: {data['Information']}")
    elif "Error Message" in data:
        print(f"API Error: {data['Error Message']}")
    else:
        print("Unexpected response structure from Alpha Vantage.")
        print("Keys received:", list(data.keys()))

def main() -> None:
    try:
        api_key = get_api_key()
        data = fetch_daily(api_key)
        show_result(data)
    except requests.exceptions.RequestException as e:
        print(f"Network or HTTP error: {e}")
    except ValueError as e:
        print(f"Failed to decode JSON response: {e}")

if __name__ == "__main__":
    main()