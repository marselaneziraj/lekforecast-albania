"""Reporting functions shared by Streamlit and tests."""

import sqlite3
from contextlib import closing
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"


def load(currency):
    with closing(sqlite3.connect(":memory:")) as db:
        pd.read_csv(DATA / "rates.csv").to_sql("rates", db, index=False)
        pd.read_csv(DATA / "paths.csv").to_sql("paths", db, index=False)
        rates = pd.read_sql(
            "SELECT * FROM rates ORDER BY date", db, parse_dates=["date"]
        ).set_index("date")
        paths = pd.read_sql(
            "SELECT * FROM paths WHERE currency=? ORDER BY origin,step",
            db,
            params=(currency,),
            parse_dates=["date", "origin"],
        )
    if (
        paths.empty
        or paths.origin.max() != rates.index.max()
        or not np.allclose(rates.loc[paths.origin, currency], paths.base)
    ):
        raise ValueError("Run benchmark.py to refresh predictions.")
    return rates, paths


def score(paths, h):
    test = paths.loc[paths.actual.notna() & paths.step.le(h)].copy()
    error = test.prediction - test.actual
    test["MAE"] = error.abs()
    test["RMSE"] = error**2
    test["MAPE %"] = 100 * error.abs() / test.actual
    test["Direction %"] = 100.0 * (
        np.sign(test.prediction - test.base) == np.sign(test.actual - test.base)
    )
    out = test.groupby("model")[["MAE", "RMSE", "MAPE %", "Direction %"]].mean()
    out["RMSE"] = np.sqrt(out.RMSE)
    if "Random Walk" in out.index and out.loc["Random Walk", "MAE"] > 0:
        out["MAE gain %"] = 100 * (1 - out.MAE / out.loc["Random Walk", "MAE"])
    return out.sort_values("MAE"), test


def projection(paths, model, h):
    group = paths.loc[paths.model.eq(model) & paths.step.le(h)].copy()
    group["error"] = (group.actual - group.prediction).abs()
    width = group.groupby("step").error.quantile(0.80)
    future = group[group.actual.isna()].set_index("step")[["date", "prediction"]].copy()
    future["lower"] = future.prediction - width
    future["upper"] = future.prediction + width
    return future


def signals(y):
    r = y.pct_change() * 100
    past = r.shift().rolling(20)
    flags = (r - past.mean()).abs() > 3 * past.std()
    return pd.DataFrame(
        {
            "Return %": r,
            "Volatility %": r.rolling(20).std() * np.sqrt(252),
            "Anomaly": flags,
        }
    )
