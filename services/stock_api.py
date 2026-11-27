"""Low-level price history fetching via yfinance."""
import pandas as pd
import streamlit as st
import yfinance as yf

from config.settings import CACHE_TTL_SECONDS, DEFAULT_INTERVAL, DEFAULT_PERIOD


@st.cache_data(ttl=CACHE_TTL_SECONDS, show_spinner=False)
def get_price_history(symbol: str, period: str = DEFAULT_PERIOD,
                      interval: str = DEFAULT_INTERVAL) -> pd.DataFrame:
    """Return OHLCV data for a ticker, with flat column names."""
    df = yf.download(symbol, period=period, interval=interval,
                     auto_adjust=False, progress=False)
    if df.empty:
        return df
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.index.name = "date"
    return df.dropna()


@st.cache_data(ttl=CACHE_TTL_SECONDS, show_spinner=False)
def get_latest_quote(symbol: str) -> dict:
    """Latest price and day change for a single ticker."""
    df = get_price_history(symbol, period="5d", interval="1d")
    if len(df) < 2:
        return {"price": None, "change": None, "change_pct": None}
    last, prev = df["Close"].iloc[-1], df["Close"].iloc[-2]
    change = last - prev
    return {"price": float(last), "change": float(change),
            "change_pct": float(change / prev * 100)}
