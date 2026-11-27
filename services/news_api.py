"""Market news via NewsAPI.org."""
import requests
import streamlit as st

from config.settings import NEWS_API_KEY, NEWS_API_URL


@st.cache_data(ttl=900, show_spinner=False)
def get_news(query: str = "Indian stock market", page_size: int = 5) -> list[dict]:
    if not NEWS_API_KEY or NEWS_API_KEY.startswith("your_"):
        return []
    params = {"q": query, "pageSize": page_size, "sortBy": "publishedAt",
              "language": "en", "apiKey": NEWS_API_KEY}
    try:
        resp = requests.get(NEWS_API_URL, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json().get("articles", [])
    except requests.RequestException:
        return []
