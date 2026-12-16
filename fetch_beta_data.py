
# MARK: Fetching historical price data for beta calculation

# Importing libraries
import os
from pathlib import Path
import requests
import pandas as pd
from dotenv import load_dotenv

# Loading .env
load_dotenv()

# API key
API_KEY = os.getenv("FMP_API_KEY")

if not API_KEY:
    raise ValueError("FMP_API_KEY was not found in .env")

# Historical data settings
symbols = {
    "MSFT": "Microsoft",
    "^GSPC": "S&P500"
}

start_date = "2021-12-10"
end_date = "2026-12-10"

# Creating folder for downloadable data
output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

# FMP base URL
base_url = "https://financialmodelingprep.com/stable"

# Fetching historical prices
for symbol, company_name in symbols.items():

    print(f"\nFetching data for {company_name} ({symbol})")

    url = f"{base_url}/historical-price-eod/full"

    params = {
        "symbol": symbol,
        "from": start_date,
        "to": end_date,
        "apikey": API_KEY
    }

    response = requests.get(url, params=params, timeout=60)

    print("Status code:", response.status_code)

    response.raise_for_status()

    data = response.json()

    if isinstance(data, dict):
        raise ValueError(f"FMP returned an error for {symbol}: {data}")

    if not data:
        raise ValueError(f"No historical data returned for {symbol}")

    # Converting response to DataFrame
    df = pd.DataFrame(data)

    # Checking essential columns
    if "date" not in df.columns or "close" not in df.columns:
        raise ValueError(f"Expected date and close columns missing for {symbol}")

    # Saving raw data
    file_symbol = "SP500" if symbol == "^GSPC" else symbol

    csv_path = output_dir / f"{file_symbol}_historical_prices.csv"
    json_path = output_dir / f"{file_symbol}_historical_prices.json"

    df.to_csv(csv_path, index=False)
    df.to_json(json_path, orient="records", indent=4)

    print(f"Records retrieved: {len(df)}")
    print(f"Saved: {csv_path}")
    print(df.head())

print("\nHistorical price collection completed.")
