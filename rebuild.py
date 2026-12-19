"""Recreate the frozen panel from Bank of Albania monthly worksheets."""

import datetime as dt
import re
import urllib.request
from pathlib import Path

import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parent
FIX = {
    (2020, 10, 4): ("06.09.2020", "06.10.2020"),
    (2022, 2, 3): ("03.03.2022", "03.02.2022"),
    (2021, 7, 1): ("02.07.2021", "01.07.2021"),
}


def parse(file):
    year = int(re.search(r"202\d", file.name)[0])
    book = openpyxl.load_workbook(file, read_only=True, data_only=True)
    for month, sheet in enumerate(book, 1):
        rows = list(sheet.iter_rows(max_row=36, max_col=80, values_only=True))
        quotes = {
            code: next(
                row
                for row in rows
                if any(code in str(cell).replace(" ", "") for cell in row[:3])
            )
            for code in ["EURO", "(USD)", "(GBP)", "(CHF)"]
        }
        headers = [
            (j, re.search(r"(\d{1,2}\.\d{2}\.\d{4})", str(x)))
            for row in rows[:12]
            for j, x in enumerate(row)
            if "DT" in str(x)
        ]
        if not 15 <= len(headers) <= 23:
            raise ValueError(sheet.title)
        for position, (j, match) in enumerate(headers, 1):
            label = match[1]
            if (year, month, position) in FIX:
                old, new = FIX[year, month, position]
                if label == old:
                    label = new
            date = dt.datetime.strptime(label, "%d.%m.%Y").date()
            if date.month != month or date.year != year or date.weekday() > 4:
                raise ValueError(date)
            yield [date] + [float(row[j + 1]) for row in quotes.values()]
    book.close()


if __name__ == "__main__":
    cache = ROOT / ".cache"
    cache.mkdir(exist_ok=True)
    records = []
    for url in (ROOT / "data/sources.txt").read_text().splitlines():
        path = cache / url.split("/")[-1]
        if not path.exists():
            with urllib.request.urlopen(url, timeout=60) as response:
                path.write_bytes(response.read())
        records.extend(parse(path))
    df = (
        pd.DataFrame(records, columns=["date", "EUR", "USD", "GBP", "CHF"])
        .sort_values("date")
        .set_index("date")
    )
    if not df.index.is_unique or not df.apply(lambda c: c.between(40, 200)).all().all():
        raise ValueError("Check duplicate dates or invalid rates")
    print(df.describe(), df.index[0], df.index[-1])
    df.to_csv(ROOT / "data/rates.csv", float_format="%.2f")
