import pandas as pd
import matplotlib.pyplot as plt
import ccxt

def main():
    # Fetch BTC data
    exchange = ccxt.binance()
    ohlcv_list = []
    since = exchange.parse8601('2017-01-01T00:00:00Z')
    while True:
        ohlcv = exchange.fetch_ohlcv('BTC/USDT', timeframe='1h', since=since, limit=1000)
        if not ohlcv:
            break
        ohlcv_list.extend(ohlcv)
        since = ohlcv[-1][0] + 3600000  # Next hour in ms
    btc = pd.DataFrame(ohlcv_list, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    btc['timestamp'] = pd.to_datetime(btc['timestamp'], unit='ms')
    btc.set_index('timestamp', inplace=True)
    btc = btc['close']  # Use closing prices as Series

    # Parameters
    lookback_hours = 730 * 24  # 2 years in hours

    # Identify 'jailed' periods: where price is strictly between rolling min and max? But that's always true unless at extremum.
    # Interpretation: Periods where price doesn't break the previous lookback's max/min for a while.
    # Better: Find periods where price stays within a range without new highs/lows for > lookback.

    # Alternative: Detect range-bound periods where price oscillates between support/resistance without breakout.

    # Simple way: For each day, check if it's in a 'jailed' period (no new high/low in recent window).

    # Let's define a 'jailed' period as consecutive days where the price is between the min and max of the previous lookback days,
    # and no breakout (price > prev max or < prev min).

    # But price is always <= historical max. Thesis likely means periods of consolidation.

    # To verify existence: Compute duration of periods where price doesn't exceed the max or go below min of a fixed lookback from start of period.

    # Function to find jailed periods
    jailed_periods = []
    current_start = None
    for i in range(lookback_hours, len(btc)):
        prev_min = btc.iloc[i-lookback_hours:i].min().item()
        prev_max = btc.iloc[i-lookback_hours:i].max().item()
        current_price = btc.iloc[i].item()
        if current_price < prev_min or current_price > prev_max:
            if current_start is not None:
                duration = i - current_start
                jailed_periods.append(duration)
                current_start = None
        else:
            if current_start is None:
                current_start = i

    # If ongoing at end
    if current_start is not None:
        duration = len(btc) - current_start
        jailed_periods.append(duration)

    # Statistics
    if jailed_periods:
        df_periods = pd.DataFrame({'duration_hours': jailed_periods})
        print("Jailed periods found:", len(jailed_periods))
        print("Average duration (hours):", df_periods['duration_hours'].mean())
        print("Max duration (hours):", df_periods['duration_hours'].max())
        print("Min duration (hours):", df_periods['duration_hours'].min() if len(jailed_periods) > 1 else "N/A")
        # Plot histogram
        plt.hist(df_periods['duration_hours'], bins=20)
        plt.title('Distribution of Jailed Period Durations (Hours)')
        plt.xlabel('Duration (hours)')
        plt.ylabel('Frequency')
        plt.savefig('jailed_periods_histogram_hours.png')
        plt.close()  # Close the figure to free memory
    else:
        print("No jailed periods found.")

if __name__ == "__main__":
    main() 