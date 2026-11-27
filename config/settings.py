import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")
NEWS_API_URL = "https://newsapi.org/v2/everything"

DEFAULT_PERIOD = "6mo"
DEFAULT_INTERVAL = "1d"
CACHE_TTL_SECONDS = 300

INDEX_SYMBOLS = {
    "NIFTY 50": "^NSEI",
    "SENSEX": "^BSESN",
}

PERIOD_OPTIONS = ["1mo", "3mo", "6mo", "1y", "2y", "5y"]

WATCHLIST_PATH = "data/watchlist.json"
HISTORICAL_DATA_PATH = "data/historical_data.csv"
