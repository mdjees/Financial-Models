[Portfolio](../../) / [Fund Operations](../)

# Mutual Fund Transaction Reconciliation

Illustrative data  
[Excel](Model.xlsx) · [Results](results.csv) · [Python](run.py) · [SQL](query.sql) · [Method](method.md)

> T02 is off by one unit despite matching cash. T03 has a cash shortfall of 10. Escalate these separately from missing records.

Can the transfer agent release the day’s confirmed subscriptions and redemptions? Check cash, signed units and reference coverage.

Run `python run.py` from this folder with Python 3. The script regenerates the output CSV files using the standard library.
