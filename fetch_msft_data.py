#We are testing the API fetching

# Importing libraries
import os
from pathlib import Path
import requests
import pandas as pd
from dotenv import load_dotenv

# loading .env
load_dotenv()

# API key 
API_KEY = os.getenv('FMP_API_KEY')

symbol = "MSFT"

# creating folder for downloadable data
output_dir = Path("data/raw")
output_dir.mkdir(parents = True, exist_ok=True)

base_url = "https://financialmodelingprep.com/stable"

endpoints = {
    "income_statement": "income-statement",
    "balance_sheet": "balance-sheet-statement",
    "cash_flow": "cash-flow-statement"
}

for name, endpoint in endpoints.items():
    url = f"{base_url}/{endpoint}"

    params = {
        "symbol": symbol,
        "limit": 5,
        "period": "annual",
        "apikey": API_KEY
    }

    response = requests.get(url, params=params, timeout = 30)

    print(response.status_code)
    data = response.json()
    if isinstance(data, dict):
        raise ValueError(f"FMP returned an error for {name}: {data}")

    if not data:
        print(f"No data returned for {name}")
        continue

    df = pd.DataFrame(data)
    
    csv_path = output_dir / f"{symbol}_{name}.csv"
    json_path = output_dir / f"{symbol}_{name}.json"

    df.to_json(json_path, orient="records", indent=4)
    df.to_csv(csv_path, index=False)

    print(f"\nSuccessfully downloaded: {name}")
    print(f"Records retrieved: {len(df)}")
    print(df.head())

print("\nData collection completed.")