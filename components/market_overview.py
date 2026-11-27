import streamlit as st

from services.market_data import get_index_quotes, get_top_movers, load_top_symbols
from utils.formatters import fmt_price


def render_market_overview() -> None:
    st.subheader("Market Overview")
    indices = get_index_quotes()
    cols = st.columns(len(indices))
    for col, (name, q) in zip(cols, indices.items()):
        delta = None if q["change"] is None else f"{q['change_pct']:+.2f}%"
        col.metric(name, fmt_price(q["price"]), delta)

    movers = get_top_movers(load_top_symbols())
    if movers.empty:
        st.info("No market data available right now.")
        return
    gainers, losers = st.columns(2)
    with gainers:
        st.markdown("**Top gainers**")
        st.dataframe(movers.head(3)[["symbol", "price", "change_pct"]], hide_index=True)
    with losers:
        st.markdown("**Top losers**")
        st.dataframe(movers.tail(3).iloc[::-1][["symbol", "price", "change_pct"]],
                     hide_index=True)
