<<<<<<< HEAD
# Live Stock Dashboard

A Streamlit dashboard for Indian markets (NIFTY 50, SENSEX) with live charts,
technical indicators, a news feed, and a personal watchlist.

## Features
- **Market Overview**: NIFTY 50, SENSEX, market movement and top stocks
- **Live Stock Charts**: price movement, candlestick and volume
- **Technical Analysis**: RSI, MACD, SMA and EMA
- **Stock Watchlist**: track selected stocks and compare performance

## Setup
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
# edit .env and add your NEWS_API_KEY
streamlit run app.py
```

## Notes
- Market data comes from Yahoo Finance via `yfinance` (NSE tickers use `.NS`).
- Data may be delayed by about 15 minutes.
=======
# live-stock-dashboard
Live Stock Dashboard is a Streamlit app for NIFTY 50 and SENSEX. It features market overview, candlestick and volume charts, RSI, MACD, SMA and EMA indicators, news headlines, and a stock watchlist with performance comparison. Built with Python, Pandas, Plotly and yfinance.
>>>>>>> f50c5170ed328dae6ab2b1c432591e9b3e7d7819
