import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from lekforecast.analysis import load, projection, score, signals

st.set_page_config(page_title="LekForecast | Albania", page_icon="📈", layout="wide")
teal, navy, orange = "#00796D", "#173B61", "#C45126"
st.markdown(
    """<style>
.block-container{padding-top:2.6rem;max-width:1350px}
[data-testid="stMetric"]{border:1px solid #dce6eb;padding:12px 18px;border-radius:12px}
h1{letter-spacing:-1.6px}
</style>""",
    unsafe_allow_html=True,
)
st.sidebar.title("LekForecast")
st.sidebar.caption("BANK OF ALBANIA  /  FX RESEARCH")
currency = st.sidebar.selectbox(
    "Currency", ["EUR", "USD", "GBP", "CHF"], format_func=lambda c: c + " / ALL"
)
panel, paths = load(currency)
y = panel[currency]
h = st.sidebar.radio("Forecast sessions", [7, 30], horizontal=True)
model = st.sidebar.selectbox("Forecast model", paths.model.unique())
st.sidebar.divider()
st.sidebar.markdown("**Historical snapshot**")
st.sidebar.write(f"{y.index[0]:%d %b %Y} – {y.index[-1]:%d %b %Y}")
st.sidebar.caption(
    "Forecasts start after the final archived quote. Dates approximate weekdays and may include public holidays."
)
st.sidebar.link_button(
    "Official archive ↗",
    "https://www.bankofalbania.org/Markets/Official_exchange_rate/Exchage_rate_archive/",
)
s = signals(y)
table, test = score(paths, h)
future = projection(paths, model, h)
folds = test.origin.nunique()
last = y.iloc[-1]


def chart(fig, unit="ALL", height=370):
    fig.update_layout(
        height=height,
        margin={"l": 10, "r": 12, "t": 15, "b": 10},
        hovermode="x unified",
        legend={"orientation": "h", "y": -0.15},
        yaxis_title=unit,
        plot_bgcolor="white",
    )
    fig.update_yaxes(gridcolor="#E6EEF1")
    st.plotly_chart(fig, width="stretch", theme=None)


def line(data, name, color):
    return go.Scatter(
        x=data.index,
        y=data.values,
        name=name,
        mode="lines",
        line={"color": color, "width": 2},
    )


def download(frame, label, filename):
    st.download_button(
        label, frame.to_csv().encode(), f"{currency}_{filename}.csv", "text/csv"
    )


st.caption("ALBANIA   /   EXCHANGE RATE LAB")
st.title(f"{currency} / ALL")
st.write(
    f"Albanian lek per 1 {currency} · A rising rate means the lek weakened against the {currency}."
)
a, b, c, d = st.columns(4)
a.metric("Last fixing", f"{last:.2f}", f"{s.iloc[-1, 0]:+.2f}% vs prior")
b.metric("20-session volatility", f"{s.iloc[-1, 1]:.2f}%")
c.metric(f"Session {h} · {model}", f"{future.prediction.iloc[-1]:.2f}")
d.metric(
    "Lowest test MAE", f"{table.MAE.iloc[0]:.3f}", table.index[0], delta_color="off"
)
history, forward, compare, risk = st.tabs(
    ["Market history", "Forecast", "Model comparison", "Risk & seasonality"]
)
with history:
    window = st.radio(
        "History window",
        ["6 months", "1 year", "3 years", "All"],
        index=3,
        horizontal=True,
    )
    sample = y.tail(
        {"6 months": 126, "1 year": 252, "3 years": 756, "All": len(y)}[window]
    )
    fig = go.Figure(
        [
            line(sample, "Official fixing", teal),
            line(y.rolling(20).mean().loc[sample.index], "20-session mean", navy),
        ]
    )
    spikes = sample[s.Anomaly.reindex(sample.index)]
    fig.add_scatter(
        x=spikes.index,
        y=spikes.values,
        name="Unusual move",
        mode="markers",
        marker={"color": orange, "size": 7},
    )
    chart(fig)
    st.caption(
        f"{len(sample):,} observations · Low {sample.min():.2f} · High {sample.max():.2f} · Change {100 * (sample.iloc[-1] / sample.iloc[0] - 1):+.2f}% · Windows use approximately 252 sessions per year."
    )
    download(panel.loc[sample.index], "Download all four currencies", "history")
with forward:
    st.subheader(f"{model} · {h} sessions")
    f = future.set_index("date")
    fig = go.Figure([line(y.tail(45), "Observed", navy)])
    fig.add_trace(line(f.upper, "Upper", teal)).update_traces(
        line_width=0, showlegend=False, selector={"name": "Upper"}
    )
    fig.add_scatter(
        x=f.index,
        y=f.lower,
        fill="tonexty",
        fillcolor="rgba(0,121,109,.16)",
        line_width=0,
        name="Historical error band",
    )
    fig.add_trace(line(pd.concat([y.tail(1), f.prediction]), "Projection", teal))
    chart(fig)
    st.info(
        f"For each step the band adds and subtracts the 80th percentile of absolute errors from {folds} previous forecasts. This small sample cannot guarantee 80% coverage."
    )
    st.dataframe(future.round(3), width="stretch")
    download(future, "Download forecast", f"{model}_{h}")
with compare:
    st.subheader("Can a model beat the last observed rate?")
    st.write(
        f"{folds} expanding windows · {len(test) // len(table)} predictions per model · steps 1 through {h} pooled"
    )
    st.dataframe(table.round(4), width="stretch")
    st.caption(
        "Positive gain means lower MAE than Random Walk. Direction compares up, down or flat against the origin. Random Walk always predicts flat."
    )
    by_fold = test.pivot_table(index="origin", columns="model", values="MAE")
    chart(
        go.Figure(
            [
                line(by_fold[m], m, col)
                for m, col in zip(by_fold, [teal, orange, navy, "#8755B0", "#BA8816"])
            ]
        ),
        "MAE · ALL",
        310,
    )
    download(
        test.reset_index(drop=True), "Download scored predictions", f"backtest_{h}"
    )
with risk:
    st.subheader("Annualized volatility")
    chart(go.Figure([line(s["Volatility %"], "Rolling volatility", teal)]), "%", 260)
    st.caption(
        "Standard deviation of 20 daily percentage changes scaled by √252. Anomalies exceed three standard deviations from the preceding 20-return mean."
    )
    st.subheader("Average return by calendar month")
    r = s["Return %"]
    seasonal = r.groupby(r.index.month).mean()
    chart(
        go.Figure(
            go.Bar(
                x=pd.date_range("2020-01-01", periods=12, freq="MS").strftime("%b"),
                y=seasonal,
                marker_color=[teal if v >= 0 else orange for v in seasonal],
            )
        ),
        "Mean daily change (%)",
        245,
    )
    st.caption(
        "Monthly averages summarize this sample. They do not establish a recurring effect."
    )
    with st.expander("Inspect flagged observations"):
        st.dataframe(s.loc[s.Anomaly].join(y).sort_index(ascending=False))
st.divider()
st.caption(
    "Source · Bank of Albania | Historical research only. No live quotes or investment advice."
)
