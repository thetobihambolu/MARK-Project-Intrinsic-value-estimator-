
# Fetching market data for MARK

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

# Company symbol
symbol = "MSFT"

# Creating folder for downloadable data
output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

# FMP base URL
base_url = "https://financialmodelingprep.com/stable"

# Company profile endpoint
url = f"{base_url}/profile"

params = {
    "symbol": symbol,
    "apikey": API_KEY
}

# Sending API request
response = requests.get(url, params=params, timeout=30)

print(response.status_code)

response.raise_for_status()

data = response.json()

if isinstance(data, dict):
    raise ValueError(f"FMP returned an error: {data}")

if not data:
    raise ValueError("No market data returned.")

# Converting response to DataFrame
df = pd.DataFrame(data)

# Saving raw data
csv_path = output_dir / f"{symbol}_market_data.csv"
json_path = output_dir / f"{symbol}_market_data.json"

df.to_json(json_path, orient="records", indent=4)
df.to_csv(csv_path, index=False)

print("\nSuccessfully downloaded market data.")
print(f"Records retrieved: {len(df)}")
print(df.head())

print("\nMarket data collection completed.")
