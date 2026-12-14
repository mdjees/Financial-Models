# Mutual fund overlap

**Independent case study · Fictional data · Portfolio weights**

How much diversification does a second fund add? Four out of eight names appear in both funds, yet **56% of capital overlaps**. Birch alone accounts for 20 points. An equal blend places 23% in Birch. Consider a single-name limit before treating a higher fund count as diversification.

## Calculation and controls

Align long-only weights by security identifier on the same date, using zero for an absent holding. Sum the lower of the two weights per security. A second calculation subtracts half the total absolute gap from one. Tests cover identical and disjoint portfolios. Rename rows to unique identifiers and avoid double counting share classes. This measures common holdings, not return correlation or sector concentration.

## Reproduce or change the scenario

1. Download this folder. Open [Model.xlsx](Model.xlsx) in Excel. The chart and summary follow the formulas on the Analysis sheet. Edit blue values in a copy and keep the row layout intact.
2. From this folder run `python -m pip install -r requirements.txt`, then `python run.py`. Python 3.10+ is recommended. Save the workbook first. The script reads literal inputs, independently calculates the outputs and replaces [results.csv](results.csv). Rates in the CSV use decimals.
3. Compare the printed summary and CSV to the recalculated workbook. For a clean rebuild, move the workbook out of this folder and run the script again. It recreates the original case only when the file is absent.

The Python checks test the original case on every run. They do not certify custom assumptions. The figures illustrate a workflow and are unsuitable for investment or accounting decisions.
