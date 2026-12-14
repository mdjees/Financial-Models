# Hedge fund NAV reconciliation

**Independent case study · Fictional data · USD, signed balances**

Should the fund release its price? **Hold for reconciliation.** The adjusted ledger and administrator agree at $100.39 per unit. Two offsetting $250 breaks still require evidence. Trace cash against the bank statement and dividends against the ex-date and payment records before release.

## Accounting logic

Sum signed assets and liabilities after a simulated approved $1,000 downward revaluation of the short position. Divide by 10,000 units outstanding at a single close. The adjustment is an input requiring independent support. Mark any absolute residual above one cent for review. Tests reconcile the signed bridge and check $500 gross breaks despite a zero net difference. This snapshot assumes accrued fees are supplied and excludes share class equalization, investor flows and incentive waterfalls.

## Reproduce or change the scenario

1. Download this folder. Open [Model.xlsx](Model.xlsx) in Excel. The chart and summary follow the formulas on the Analysis sheet. Edit blue values in a copy and keep the row layout intact.
2. From this folder run `python -m pip install -r requirements.txt`, then `python run.py`. Python 3.10+ is recommended. Save the workbook first. The script reads literal inputs, independently calculates the outputs and replaces [results.csv](results.csv). Rates in the CSV use decimals.
3. Compare the printed summary and CSV to the recalculated workbook. For a clean rebuild, move the workbook out of this folder and run the script again. It recreates the original case only when the file is absent.

The Python checks test the original case on every run. They do not certify custom assumptions. The figures illustrate a workflow and are unsuitable for investment or accounting decisions.
