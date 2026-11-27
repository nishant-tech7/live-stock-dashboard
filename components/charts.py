import plotly.graph_objects as go
from plotly.subplots import make_subplots


def price_chart(df, symbol: str, show_indicators: bool = True):
    fig = make_subplots(rows=3, cols=1, shared_xaxes=True,
                        row_heights=[0.6, 0.2, 0.2], vertical_spacing=0.03)
    fig.add_trace(go.Candlestick(x=df.index, open=df["Open"], high=df["High"],
                                 low=df["Low"], close=df["Close"], name="Price"),
                  row=1, col=1)
    if show_indicators:
        fig.add_trace(go.Scatter(x=df.index, y=df["SMA_20"], name="SMA 20",
                                 line=dict(width=1.5)), row=1, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df["EMA_12"], name="EMA 12",
                                 line=dict(width=1.5, dash="dot")), row=1, col=1)
    fig.add_trace(go.Bar(x=df.index, y=df["Volume"], name="Volume"), row=2, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df["RSI_14"], name="RSI 14"), row=3, col=1)
    fig.add_hline(y=70, line_dash="dash", row=3, col=1)
    fig.add_hline(y=30, line_dash="dash", row=3, col=1)
    fig.update_layout(title=symbol, height=700, xaxis_rangeslider_visible=False,
                      template="plotly_white", margin=dict(l=10, r=10, t=50, b=10))
    return fig


def comparison_chart(df):
    fig = go.Figure()
    for col in df.columns:
        fig.add_trace(go.Scatter(x=df.index, y=df[col], name=col, mode="lines"))
    fig.update_layout(title="Relative performance (base = 100)",
                      template="plotly_white", height=450, yaxis_title="Indexed value")
    return fig
