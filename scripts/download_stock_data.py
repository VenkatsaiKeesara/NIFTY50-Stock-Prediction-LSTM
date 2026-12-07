import pandas as pd
import yfinance as yf
import requests
import os
import time
from datetime import datetime, timedelta

# -----------------------------
# Download latest NIFTY 50 list
# -----------------------------

url = "https://archives.nseindia.com/content/indices/ind_nifty50list.csv"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

# Read CSV directly from response
from io import StringIO
nifty_df = pd.read_csv(StringIO(response.text))

# Convert NSE symbols to Yahoo Finance symbols
symbols = [symbol + ".NS" for symbol in nifty_df["Symbol"].tolist()]

print(f"\nFound {len(symbols)} NIFTY 50 Stocks\n")

# -----------------------------
# Date Range
# -----------------------------

start_date = "2010-01-01"

# Yesterday
end_date = (datetime.today() - timedelta(days=1)).strftime("%Y-%m-%d")

# -----------------------------
# Output Folder
# -----------------------------

output_folder = "NIFTY50_Datasets"
os.makedirs(output_folder, exist_ok=True)

failed = []

# -----------------------------
# Download Data
# -----------------------------

for symbol in symbols:

    print(f"Downloading {symbol}...")

    success = False

    for attempt in range(3):

        try:

            df = yf.download(
                symbol,
                start=start_date,
                end=end_date,
                progress=False,
                auto_adjust=False,
                threads=False
            )

            if not df.empty:

                df.to_csv(
                    os.path.join(output_folder, f"{symbol}.csv")
                )

                print(f"✓ Saved {symbol}")

                success = True

                break

        except Exception as e:
            print(e)

        print(f"Retry {attempt+1}/3")
        time.sleep(2)

    if not success:
        failed.append(symbol)

print("\n========================")
print("Download Completed")
print("========================")

print(f"Downloaded: {len(symbols)-len(failed)}")

if failed:
    print("\nFailed Symbols:")
    print(failed)
else:
    print("\nAll NIFTY 50 datasets downloaded successfully!")
