# Acquisition EPS sensitivity

**Independent case study · Fictional data · INR crore, shares in crore, EPS in INR**

At a ₹250 crore purchase price, the base deal adds **0.91% to EPS**. New shares total 5 crore. Combined income of ₹111 crore over 55 crore shares produces ₹2.02 per share versus ₹2 standalone. The stress case dilutes earnings. Ask how much synergy survives integration costs before accepting the base case.

## Mechanics

The acquirer earns ₹100 crore on 50 crore shares and issues equity at ₹25. Debt finances the indicated purchase fraction. Target earnings are after tax. Deduct incremental interest and apply 25% tax to pretax changes. Solve for pretax synergy at unchanged EPS, allowing a negative result when earnings can absorb dis-synergies. Tests reprice every break-even case and check funding extremes. Full-year close assumed, excluding fees, purchase accounting, refinancing and leverage constraints. Accretion alone cannot demonstrate value creation.

## Reproduce or change the scenario

1. Download this folder. Open [Model.xlsx](Model.xlsx) in Excel. The chart and summary follow the formulas on the Analysis sheet. Edit blue values in a copy and keep the row layout intact.
2. From this folder run `python -m pip install -r requirements.txt`, then `python run.py`. Python 3.10+ is recommended. Save the workbook first. The script reads literal inputs, independently calculates the outputs and replaces [results.csv](results.csv). Rates in the CSV use decimals.
3. Compare the printed summary and CSV to the recalculated workbook. For a clean rebuild, move the workbook out of this folder and run the script again. It recreates the original case only when the file is absent.

The Python checks test the original case on every run. They do not certify custom assumptions. The figures illustrate a workflow and are unsuitable for investment or accounting decisions.
