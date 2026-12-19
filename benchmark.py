"""Build a single consistent set of predictions for the dashboard."""

import os

for key in (
    "TF_NUM_INTEROP_THREADS",
    "TF_NUM_INTRAOP_THREADS",
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
):
    os.environ.setdefault(key, "1")
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from lekforecast.models import MODELS, forecast


def paths(y, model, folds=8):
    if len(y) < 30 * folds + 250:
        raise ValueError("Insufficient training history")
    for fold in range(folds, -1, -1):
        cut = len(y) - 30 * fold
        train = y.iloc[:cut]
        predicted = forecast(train, model, 30)
        if not np.isfinite(predicted).all() or min(predicted) <= 0:
            raise ValueError(model)
        dates = (
            y.index[cut : cut + 30]
            if fold
            else pd.bdate_range(train.index[-1], periods=31)[1:]
        )
        yield pd.DataFrame(
            {
                "currency": y.name,
                "model": model,
                "origin": train.index[-1],
                "base": train.iloc[-1],
                "step": np.arange(1, 31),
                "date": dates,
                "actual": y.iloc[cut : cut + 30].values if fold else np.nan,
                "prediction": predicted,
            }
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--models", nargs="+", choices=MODELS, default=MODELS)
    parser.add_argument("--folds", type=int, choices=range(4, 31), default=8)
    args = parser.parse_args()
    data = Path(__file__).resolve().parent / "data"
    panel = pd.read_csv(data / "rates.csv", index_col="date", parse_dates=True)
    runs = []
    for model in args.models:
        for name, y in panel.items():
            print(model, name, flush=True)
            runs.extend(paths(y, model, args.folds))
    pd.concat(runs).to_csv(data / "paths.tmp", index=False, float_format="%.9f")
    (data / "paths.tmp").replace(data / "paths.csv")
