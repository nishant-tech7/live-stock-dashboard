from pathlib import Path

import streamlit as st

from analysis.returns_analysis import annualised_volatility, cumulative_returns
from analysis.stock_comparison import compare_performance
from analysis.technical_indicators import add_all_indicators
from components.charts import comparison_chart, price_chart
from components.market_overview import render_market_overview
from components.sidebar import render_sidebar
from components.stock_cards import render_stock_cards
from services.news_api import get_news
from services.stock_api import get_price_history
from utils.helpers import load_watchlist

st.set_page_config(page_title="Live Stock Dashboard", page_icon="📈", layout="wide")
css = Path(__file__).parent / "assets" / "style.css"
st.markdown(f"<style>{css.read_text()}</style>", unsafe_allow_html=True)

controls = render_sidebar()
watchlist = load_watchlist()

st.title("Live Stock Dashboard")
tab_market, tab_chart, tab_ta, tab_watch, tab_news = st.tabs(
    ["Market Overview", "Live Charts", "Technical Analysis", "Watchlist", "News"])

with tab_market:
    render_market_overview()

with tab_chart:
    df = get_price_history(controls["symbol"], period=controls["period"])
    if df.empty:
        st.warning("No price data returned for this symbol.")
    else:
        df = add_all_indicators(df)
        st.plotly_chart(price_chart(df, controls["symbol"]), use_container_width=True)

with tab_ta:
    df = get_price_history(controls["symbol"], period=controls["period"])
    if df.empty:
        st.warning("No price data returned for this symbol.")
    else:
        df = add_all_indicators(df)
        last = df.iloc[-1]
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("RSI (14)", f"{last['RSI_14']:.1f}")
        c2.metric("MACD", f"{last['macd']:.2f}")
        c3.metric("SMA 20", f"{last['SMA_20']:.2f}")
        c4.metric("EMA 12", f"{last['EMA_12']:.2f}")
        st.caption(f"Annualised volatility: {annualised_volatility(df['Close']):.1f}%")
        st.dataframe(df[["Close", "SMA_20", "SMA_50", "EMA_12", "RSI_14", "macd", "signal"]]
                     .tail(20).round(2), use_container_width=True)

with tab_watch:
    render_stock_cards(watchlist)
    st.subheader("Compare performance")
    symbols = [w["symbol"] for w in watchlist]
    picked = st.multiselect("Select stocks", symbols, default=symbols[:3])
    if picked:
        comp = compare_performance(picked, controls["period"])
        st.plotly_chart(comparison_chart(comp), use_container_width=True)
        returns = {s: cumulative_returns(get_price_history(s, controls["period"])["Close"])
                   .iloc[-1] for s in picked}
        st.dataframe({"Return %": returns}, use_container_width=True)

with tab_news:
    articles = get_news()
    if not articles:
        st.info("Add a valid NEWS_API_KEY to .env to see headlines.")
    for a in articles:
        st.markdown(f"**[{a['title']}]({a['url']})**  \n{a.get('source', {}).get('name', '')}")
