"""Forecast one path using only data available at its origin."""

import numpy as np
import pandas as pd

MODELS = ["Random Walk", "ARIMA", "Prophet", "XGBoost", "LSTM"]


def forecast(y, model, h):
    last = y.iloc[-1]
    if model == "Random Walk":
        return np.full(h, last)
    if model == "ARIMA":
        from statsmodels.tsa.arima.model import ARIMA

        return ARIMA(y.to_numpy(), order=(1, 1, 1)).fit().forecast(h)
    if model == "Prophet":
        from prophet import Prophet

        reg = Prophet(
            daily_seasonality=False,
            weekly_seasonality=True,
            yearly_seasonality=True,
            uncertainty_samples=0,
        )
        reg.fit(pd.DataFrame({"ds": y.index, "y": y.values}), seed=42)
        future = pd.DataFrame({"ds": pd.bdate_range(y.index[-1], periods=h + 1)[1:]})
        return reg.predict(future).yhat.to_numpy()
    if model not in MODELS:
        raise ValueError(model)
    from sklearn.preprocessing import StandardScaler

    scaler = StandardScaler()
    returns = scaler.fit_transform(np.diff(np.log(y.values))[:, None]).ravel()
    windows = np.lib.stride_tricks.sliding_window_view(returns, 21).copy()
    X, target = windows[:, :20], windows[:, 20]
    if model == "XGBoost":
        from xgboost import XGBRegressor

        reg = XGBRegressor(
            n_estimators=60, max_depth=3, learning_rate=0.05, n_jobs=1, random_state=42
        )
        reg.fit(X, target)

        def step(x):
            return reg.predict(x)[0]
    else:
        import tensorflow as tf

        tf.keras.backend.clear_session()
        tf.keras.utils.set_random_seed(42)
        reg = tf.keras.Sequential(
            [
                tf.keras.Input((20, 1)),
                tf.keras.layers.LSTM(16),
                tf.keras.layers.Dense(1),
            ]
        )
        reg.compile(optimizer="adam", loss="mse")
        for _ in range(5):
            for i in range(0, len(X), 64):
                reg.train_on_batch(X[i : i + 64, :, None], target[i : i + 64, None])

        def step(x):
            return reg(x[:, :, None], training=False).numpy()[0, 0]

    state = returns[-20:].copy()
    predicted = []
    for _ in range(h):
        value = step(state[None, :])
        predicted.append(value)
        state = np.r_[state[1:], value]
    return last * np.exp(
        np.cumsum(scaler.inverse_transform(np.array(predicted)[:, None]).ravel())
    )
