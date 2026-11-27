import streamlit as st

from services.stock_api import get_latest_quote
from utils.formatters import fmt_change, fmt_price


def render_stock_cards(watchlist: list[dict]) -> None:
    if not watchlist:
        st.info("Your watchlist is empty. Add a ticker from the sidebar.")
        return
    cols = st.columns(min(len(watchlist), 4))
    for i, item in enumerate(watchlist):
        q = get_latest_quote(item["symbol"])
        direction = "up" if (q["change"] or 0) >= 0 else "down"
        with cols[i % len(cols)]:
            st.markdown(
                f"""<div class="card">
                <div class="card-name">{item['name']}</div>
                <div class="card-symbol">{item['symbol']}</div>
                <div class="card-price">{fmt_price(q['price'])}</div>
                <div class="{direction}">{fmt_change(q['change'], q['change_pct'])}</div>
                </div>""",
                unsafe_allow_html=True)
