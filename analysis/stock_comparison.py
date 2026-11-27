"""Compare watchlist performance on a common base of 100."""
import pandas as pd

from services.stock_api import get_price_history


def compare_performance(symbols: list[str], period: str) -> pd.DataFrame:
    frames = {}
    for sym in symbols:
        df = get_price_history(sym, period=period)
        if not df.empty:
            frames[sym] = df["Close"] / df["Close"].iloc[0] * 100
    return pd.DataFrame(frames)
