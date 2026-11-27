"""Watchlist persistence."""
import json

from config.settings import WATCHLIST_PATH


def load_watchlist() -> list[dict]:
    with open(WATCHLIST_PATH, encoding="utf-8") as f:
        return json.load(f).get("watchlist", [])


def save_watchlist(items: list[dict]) -> None:
    with open(WATCHLIST_PATH, encoding="utf-8") as f:
        data = json.load(f)
    data["watchlist"] = items
    with open(WATCHLIST_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
