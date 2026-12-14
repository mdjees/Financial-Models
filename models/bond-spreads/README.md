# Corporate spread monitor

**Independent case study · Fictional data · Yields in decimals, spreads in basis points**

Weeks 4 and 7 breach the **25 bp widening rule**. Before escalating, verify quote freshness and compare issuer peers. These are simulated observations of one INR corporate bond, not live quotes or credit ratings.

## Benchmark

Linearly interpolate between same-day two- and five-year government yields at the remaining maturity. Subtract the result from corporate yield and multiply by 10,000. Week one has zero change by convention. The example holds the benchmark curve steady to isolate tenor roll and changes in the corporate yield. This is a simple yield spread, not an option-adjusted or zero-volatility spread. Tests check endpoint yields and expected review weeks.

## Reproduce or change the scenario

1. Download this folder. Open [Model.xlsx](Model.xlsx) in Excel. The chart and summary follow the formulas on the Analysis sheet. Edit blue values in a copy and keep the row layout intact.
2. From this folder run `python -m pip install -r requirements.txt`, then `python run.py`. Python 3.10+ is recommended. Save the workbook first. The script reads literal inputs, independently calculates the outputs and replaces [results.csv](results.csv). Rates in the CSV use decimals.
3. Compare the printed summary and CSV to the recalculated workbook. For a clean rebuild, move the workbook out of this folder and run the script again. It recreates the original case only when the file is absent.

The Python checks test the original case on every run. They do not certify custom assumptions. The figures illustrate a workflow and are unsuitable for investment or accounting decisions.
