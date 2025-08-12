import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

def main():
    # Fetch BTC data
    btc = yf.download('BTC-USD', start='2015-01-01', end=None)['Close']

    # Parameters
    lookback_days = 730  # 2 years for min/max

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
    for i in range(lookback_days, len(btc)):
        prev_min = btc.iloc[i-lookback_days:i].min().item()
        prev_max = btc.iloc[i-lookback_days:i].max().item()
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
        df_periods = pd.DataFrame({'duration_days': jailed_periods})
        print("Jailed periods found:", len(jailed_periods))
        print("Average duration:", df_periods['duration_days'].mean())
        print("Max duration:", df_periods['duration_days'].max())
        print("Min duration:", df_periods['duration_days'].min() if len(jailed_periods) > 1 else "N/A")
        # Plot histogram
        plt.hist(df_periods['duration_days'], bins=20)
        plt.title('Distribution of Jailed Period Durations')
        plt.xlabel('Duration (days)')
        plt.ylabel('Frequency')
        plt.savefig('jailed_periods_histogram.png')
        plt.close()  # Close the figure to free memory
    else:
        print("No jailed periods found.")

if __name__ == "__main__":
    main() 