# 13-week cash forecast

**Independent case study · Fictional data · INR lakh**

Does the credit facility protect the reserve? The ₹50 lakh limit is exhausted in week 5. In week 8 the model shows a **₹23 lakh reserve shortfall**, including ₹3 lakh of uncovered payments. Arrange additional funding or accelerate collections before week 5. Cash below zero denotes an unfunded requirement.

## Funding rule

Start with ₹40 lakh and no borrowing. Treat all outflows as positive. Draw enough to restore a ₹20 lakh reserve subject to the facility limit, then sweep future surplus to repay outstanding balances. Tests check the maximum gap, full repayment and cash bridge. This simple weekly illustration excludes interest, commitment fees and intraday timing.

## Reproduce or change the scenario

1. Download this folder. Open [Model.xlsx](Model.xlsx) in Excel. The chart and summary follow the formulas on the Analysis sheet. Edit blue values in a copy and keep the row layout intact.
2. From this folder run `python -m pip install -r requirements.txt`, then `python run.py`. Python 3.10+ is recommended. Save the workbook first. The script reads literal inputs, independently calculates the outputs and replaces [results.csv](results.csv). Rates in the CSV use decimals.
3. Compare the printed summary and CSV to the recalculated workbook. For a clean rebuild, move the workbook out of this folder and run the script again. It recreates the original case only when the file is absent.

The Python checks test the original case on every run. They do not certify custom assumptions. The figures illustrate a workflow and are unsuitable for investment or accounting decisions.
