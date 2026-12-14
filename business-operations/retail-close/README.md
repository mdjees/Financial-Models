[Portfolio](../../) / [Business Operations](../)

# Three-way retail close

Synthetic transactions  
[Python](run.py)

> ERP and billing each contain 100 rows, yet ERP is £3.87 higher. One extra £12.74 posting, a missing £11.37 and a £2.50 variance explain the difference.

Can Finance reconcile bookings, billing and ledger entries despite duplicates and missing records?

Run `python generate.py` to reset the fictional exports. SQL groups each source by reference before joining the union of keys. This keeps duplicates from multiplying the other two balances. The controls check row counts and signed pence. The timing rule allows two calendar days.

[Controls](outputs/controls.csv) · [Seven exceptions](outputs/exceptions.csv) · [Matching logic](sql/reconcile.sql)

Start with SIM-002 and compare both ERP records. Confirm the posting history before reversing anything. The example assumes one posting per system per invoice.

Run `python run.py` from this folder with Python 3. The script regenerates the output CSV files using the standard library.
