import requests
import pandas as pd

url = "https://data.alpaca.markets/v1beta3/crypto/us/bars"
headers = {"accept": "application/json"}

params = {
    "symbols": "BTC/USD",
    "timeframe": "5T",
    "start": "2023-01-01T00:00:00Z",
    "limit": 10000,
    "sort": "asc"
}

all_bars = []

while True:
    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    # Append current page results
    if "bars" in data and "BTC/USD" in data["bars"]:
        all_bars.extend(data["bars"]["BTC/USD"])

    # Check for pagination
    next_token = data.get("next_page_token")
    if not next_token:
        break  # No more pages

    # Update params with next page token
    params["page_token"] = next_token

# Convert to DataFrame
df = pd.DataFrame(all_bars)

# Save to CSV
df.to_csv("btc_usd_bars.csv", index=False)

print(f"Saved {len(df)} rows to btc_usd_bars.csv")
