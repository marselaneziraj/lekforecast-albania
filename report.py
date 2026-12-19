"""Print the README ranking and export full precision performance metrics."""

import pandas as pd

from lekforecast.analysis import DATA, load, score

rows = []
for currency in ["EUR", "USD", "GBP", "CHF"]:
    _, paths = load(currency)
    for horizon in [7, 30]:
        table, _ = score(paths, horizon)
        rows.append(table.assign(currency=currency, horizon=horizon))
        print(
            f"| {currency}/ALL | {horizon} | {table.index[0]} | {table.MAE.iloc[0]:.4f} | {table.loc['Random Walk', 'MAE']:.4f} | {table['MAE gain %'].iloc[0]:.2f}% |"
        )
pd.concat(rows).to_csv(DATA / "metrics.csv")
