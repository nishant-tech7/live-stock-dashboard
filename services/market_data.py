"""Market-level data: indices and top-mover table."""
import json

import pandas as pd

from config.settings import INDEX_SYMBOLS, WATCHLIST_PATH
from services.stock_api import get_latest_quote


def get_index_quotes() -> dict:
    return {name: get_latest_quote(sym) for name, sym in INDEX_SYMBOLS.items()}


def get_top_movers(symbols: list[str]) -> pd.DataFrame:
    rows = [{"symbol": sym, **get_latest_quote(sym)} for sym in symbols]
    df = pd.DataFrame(rows).dropna(subset=["change_pct"])
    return df.sort_values("change_pct", ascending=False).reset_index(drop=True)


def load_top_symbols() -> list[str]:
    with open(WATCHLIST_PATH, encoding="utf-8") as f:
        return json.load(f).get("top_stocks", [])
