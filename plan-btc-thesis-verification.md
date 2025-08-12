# BTC Trading Thesis Verification Plan

## Goal
Verify the thesis: "We can trade BTC profitably in periods when its price is between the max and min of a longer historical period." Fetch public BTC data and analyze.

## Interpretation and Critique
- Thesis is vague: Price is *always* between historical global min/max, so that can't be. Likely means between rolling min/max over a lookback window (e.g., 1-year max/min), identifying range-bound periods for trading (buy at min, sell at max?).
- Be critical: This resembles a simple mean-reversion strategy in ranges, but BTC is volatile/trending; may not hold. We'll backtest to check profitability vs. buy-and-hold.
- Keep simple: Use Python for data fetch/analysis. No custom trading logic from scratch; leverage libs like yfinance for data, pandas for analysis.

## Why This Approach
- Public data: Use yfinance for free historical BTC-USD data (daily/ hourly).
- Libs: yfinance (data), pandas (analysis), matplotlib (viz). If needed, backtrader or similar for simulation, but minimize – simple pandas calcs first.
- Minimal code: Script to fetch data, compute rolling min/max, identify periods, simulate trades (e.g., buy low/sell high in range).
- Cross-check: Compare strategy returns vs. benchmark.

## High-Level Steps (Small PRs)
1. **PR1: Add Plan** - Create this plan.md (current).
2. **PR2: Setup Python Env** - Add pyproject.toml with deps (yfinance, pandas, matplotlib), script skeleton.
3. **PR3: Data Fetch** - Script to fetch/store BTC data (e.g., 2015-now, daily).
4. **PR4: Analysis Logic** - Compute rolling windows, identify ranges, simulate trades.
5. **PR5: Verification and Viz** - Run analysis, plot results, document findings in README.

## Detailed Notes
- Data: yfinance.download('BTC-USD', start='2015-01-01')
- Define: Lookback=365 days; if price in [rolling_min, rolling_max], consider "in range" – but thesis says "between 2 lines always max min" – interpret as trading within historical range.
- Verification: Simulate strategy (e.g., buy when below mid-range, sell above); compute returns, Sharpe ratio.
- Improvements: Test multiple windows; add transaction costs.
- Risks: Overfitting; past performance ≠ future. Thesis may be false – BTC trends more than ranges.
- No trading: Just verification, no live trading.

## Progress
- Committed plan to master (commit 11e3e1b).
- Created .venv with uv, added deps: yfinance, pandas, matplotlib.
- Added btc_analysis.py: Fetches BTC data, attempts to identify 'jailed' periods (consecutive days without breaking rolling min/max), computes stats on duration/frequency, plots histogram.
- Critique: Logic may not perfectly capture 'jailed' – price rarely stays strictly inside prior range without touching bounds. Run and review results; adjust if needed.
- Initialized pyproject.toml with uv init --app.
- Fixed bug in btc_analysis.py: Made btc a Series, removed unused rolling calcs.
- Added .item() to extract scalars from assumed single-column DataFrame for comparisons.
- Run results: Found 117 jailed periods, average 27.68 days, max 410 days, min 1 day. Histogram would show distribution but not displayed in terminal (non-interactive).
- 2-year lookback results: Found 73 jailed periods, average 40.70 days, max 1042 days, min 1 day.
- Hourly data analysis (2-year lookback in hours): Found 192 periods, average 270.77 hours (~11.3 days), max 10567 hours (~440 days), min 1 hour. Plot saved to jailed_periods_histogram_hours.png. Data from 2017 (Binance start) with 69890 hourly points.
- Updated script to fetch and save only last 2 years of hourly BTC/USDT data to btc_hourly_last_2_years.csv.

Next: Say "continue" for PR3 or refinements.

Update this plan with progress after each commit/PR. 