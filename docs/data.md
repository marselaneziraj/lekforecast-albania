# From monthly worksheets to a daily panel

[Bank of Albania exchange rate archive](https://www.bankofalbania.org/Markets/Official_exchange_rate/Exchage_rate_archive/) · [Six source workbooks](../data/sources.txt)

Each workbook has twelve sheets. The importer searches for date headers and the four currency labels. It reads the **lek per unit** column to the right of each header, skipping USD cross-rates and monthly averages. It retains the observed days only and writes rates to two decimal places.

Three date labels were interpreted using their worksheet and surrounding entries. These are project assumptions, not corrections issued by the Bank. The quoted values were retained.

| Sheet | Position among daily entries | Printed date | Assigned date |
|---|---:|---|---|
| October 2020 | 4 | 06 Sep 2020 | 06 Oct 2020 |
| July 2021 | 1 | 02 Jul 2021, repeated in the second position | 01 Jul 2021 |
| February 2022 | 3 | 03 Mar 2022 | 03 Feb 2022 |

The importer rejects duplicate dates, weekend labels, mismatched years or months, and quotes outside a broad sanity range for these four series. It does not certify that every publication day is present.

## Output fields

- **rates.csv** stores one row per fixing date with EUR, USD, GBP and CHF in ALL per unit.
- **paths.csv** identifies each forecast by currency, model, origin (last observed date) and step (1–30). Base is the last observed rate. Date is the target date, actual is the held-out rate, and prediction is the model estimate. Blank actuals identify the projection made at the end of the archive.
- SQLite runs in memory so opening the dashboard leaves the source files unchanged.

For the historical evaluation, step numbers refer to actual published observations. Prophet projects onto the next weekdays without knowing the publication calendar. A holiday can shift its calendar features relative to the observed sequence. Future weekday labels are approximate for every model.
