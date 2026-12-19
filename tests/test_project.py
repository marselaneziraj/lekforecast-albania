from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from benchmark import paths as rolling
from lekforecast.analysis import load, projection, score, signals
from lekforecast.models import MODELS


@pytest.mark.parametrize("currency", ["EUR", "USD", "GBP", "CHF"])
def test_snapshot(currency):
    rates, p = load(currency)
    assert (
        len(rates) == 1472
        and rates.index.is_unique
        and rates.index.is_monotonic_increasing
    )
    assert (rates > 0).all().all()
    assert rates.loc["2025-01-06"].tolist() == [98.23, 94.92, 118.37, 104.8]
    assert (p.origin < p.date).all()
    assert set(p.model) == set(MODELS)
    assert p.groupby(["model", "origin"]).size().eq(30).all()
    assert p.groupby("model").origin.nunique().eq(9).all()
    assert not p.duplicated(["model", "date"]).any()
    observed = p.dropna()
    np.testing.assert_allclose(observed.actual, rates.loc[observed.date, currency])
    rw = p[p.model == "Random Walk"]
    assert rw.prediction.eq(rw.base).all()
    for h in [7, 30]:
        table, test = score(p, h)
        assert len(test) == h * 8 * 5 and table.notna().all().all()
        for model in MODELS:
            f = projection(p, model, h)
            assert (
                len(f) == h
                and (f.lower <= f.prediction).all()
                and (f.prediction <= f.upper).all()
            )


def test_metrics():
    data = pd.DataFrame(
        {
            "model": ["Random Walk"] * 2,
            "step": [1, 2],
            "prediction": [10, 10],
            "actual": [8, 11],
            "base": [10, 10],
        }
    )
    row = score(data, 2)[0].iloc[0]
    np.testing.assert_allclose(row, [1.5, np.sqrt(2.5), 50 * (2 / 8 + 1 / 11), 0, 0])


def test_future_changes_do_not_affect_first_origin():
    panel, _ = load("EUR")
    y = panel.EUR.copy()
    original = next(rolling(y, "Random Walk"))
    y.iloc[-240:] *= 2
    changed = next(rolling(y, "Random Walk"))
    assert changed.prediction.equals(original.prediction)
    assert not changed.actual.equals(original.actual)


def test_outlier():
    assert signals(pd.Series([100.0] * 22 + [120.0])).Anomaly.iloc[-1]


def test_dashboard():
    app = AppTest.from_file(
        str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=25
    ).run()
    assert not app.exception
    app.sidebar.selectbox[0].select("GBP")
    app.sidebar.selectbox[1].select("LSTM")
    app.sidebar.radio[0].set_value(30).run()
    assert not app.exception
    assert app.title[0].value == "GBP / ALL"
    assert len(app.dataframe[0].value) == 30
