import pandas as pd
import matplotlib.pyplot as plt
import ccxt
import time

def main():
    # Fetch BTC data
    exchange = ccxt.binance()
    # Parameters
    two_years_ms = 2 * 365 * 24 * 3600 * 1000
    since = int(time.time() * 1000) - two_years_ms

    ohlcv_list = []
    while True:
        ohlcv = exchange.fetch_ohlcv('BTC/USDT', timeframe='1h', since=since, limit=1000)
        if not ohlcv:
            break
        ohlcv_list.extend(ohlcv)
        since = ohlcv[-1][0] + 3600000  # Next hour

    btc = pd.DataFrame(ohlcv_list, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    btc['timestamp'] = pd.to_datetime(btc['timestamp'], unit='ms')
    btc.set_index('timestamp', inplace=True)

    # Save to CSV
    btc.to_csv('btc_hourly_last_2_years.csv')
    print("Saved hourly BTC data for last 2 years to btc_hourly_last_2_years.csv")

if __name__ == "__main__":
    main() 