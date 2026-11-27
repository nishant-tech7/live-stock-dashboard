import streamlit as st

from config.settings import PERIOD_OPTIONS
from utils.helpers import load_watchlist, save_watchlist


def render_sidebar() -> dict:
    st.sidebar.title("📈 Controls")
    period = st.sidebar.selectbox("History period", PERIOD_OPTIONS,
                                  index=PERIOD_OPTIONS.index("6mo"))
    watchlist = load_watchlist()
    names = {w["symbol"]: w["name"] for w in watchlist}
    selected = st.sidebar.selectbox("Stock", list(names), format_func=names.get)

    st.sidebar.divider()
    st.sidebar.subheader("Add to watchlist")
    with st.sidebar.form("add_symbol", clear_on_submit=True):
        new_sym = st.text_input("Ticker (e.g. WIPRO.NS)")
        new_name = st.text_input("Display name")
        if st.form_submit_button("Add") and new_sym:
            sym = new_sym.strip().upper()
            if sym not in names:
                watchlist.append({"symbol": sym, "name": new_name or sym})
                save_watchlist(watchlist)
                st.cache_data.clear()
                st.rerun()
    return {"period": period, "symbol": selected}
