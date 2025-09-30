import requests
import os
import csv
from dotenv import load_dotenv
load_dotenv()

POLYGON_API_KEY = os.getenv('POLYGON_API_KEY')

print(POLYGON_API_KEY)

LIMIT = 1000  # Reduced limit to avoid rate limiting
MAX_TICKERS = 5000  # Maximum total tickers to fetch

url = f'https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}'
response = requests.get(url)
tickers = []

data = response.json()
for ticker in data['results']:
    tickers.append(ticker)

while 'next_url' in data and len(tickers) < MAX_TICKERS:
    print(f'requesting next page, current count: {len(tickers)}')
    response = requests.get(data['next_url'] + f'&apiKey={POLYGON_API_KEY}')
    data = response.json()
    
    for ticker in data['results']:
        if len(tickers) >= MAX_TICKERS:
            break
        tickers.append(ticker)
    
    # Add a small delay to be respectful to the API
    import time
    time.sleep(0.1)  # 100ms delay between requests

example_ticker = {'ticker': 'HTOO', 'name': 'Fusion Fuel Green PLC Class A Ordinary Shares', 'market': 'stocks', 'locale': 'us', 'primary_exchange': 'XNAS', 'type': 'CS', 'active': True, 'currency_name': 'usd', 'cik': '0001819794', 'last_updated_utc': '2025-09-22T06:09:46.367915457Z'}

print(len(tickers))

# Write tickers to CSV file with the same schema as example_ticker
csv_filename = 'tickers.csv'
fieldnames = list(example_ticker.keys())

with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    
    for ticker in tickers:
        # Ensure all fields from example_ticker are present
        row = {}
        for field in fieldnames:
            row[field] = ticker.get(field, '')  # Use empty string if field is missing
        
        writer.writerow(row)

print(f"Tickers written to {csv_filename}")

