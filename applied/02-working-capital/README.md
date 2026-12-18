# Where did V-Mart's 24 days of inventory improvement go?

**FP&A and retail operations • Intermediate • Excel and Python**

V-Mart held 169 days of stock in FY25 and 145 in FY26. At first glance that looks like 24 days of cash released. Then I checked suppliers. Payable days fell from 88 to 72, so the business lost 16 days of supplier financing. The cash conversion cycle shortened by just **eight days**.

| Standalone retailer | FY25 published cycle | FY26 published cycle | Change in debtor days | Change in inventory days | Effect of paying earlier (+) or later (−) | Rebuilt change |
|---|---:|---:|---:|---:|---:|---:|
| Avenue Supermarts (DMart) | 30 | 30 | 0 | +1 | −1 | 0 |
| Trent | 45 | 36 | 0 | −4 | −4 | −8 |
| V-Mart Retail | 81 | 73 | 0 | −24 | +16 | −8 |

Trent's published change is −9 days. Its FY25 components give 1 + 80 − 37 = 44 days against a published 45. Keep the one-day gap visible. It is consistent with rounding of the individual components. There is no reason to force one input to match.

**Decision.** Start with a small inventory pilot, using each retailer's own stock history. DMart's 36 inventory days and V-Mart's 145 tell us little about which specific stores have excess stock. Different assortments, seasons and replenishment schedules make a common target risky. A buyer should also ask whether quicker supplier payment earned a discount before trying to reverse it.

## Data and verification

[Annual extract](data.csv) · [Rebuild script](analysis.py) · [Cycle checks](results.csv) · [81 scenarios](scenarios.csv)

Run `python analysis.py` from this directory using Python 3.8+ with no extra packages. The two output files are regenerated. The observed input file is left untouched.

1. Open Screener's standalone pages for [DMart](https://www.screener.in/company/DMART/), [Trent](https://www.screener.in/company/TRENT/) and [V-Mart](https://www.screener.in/company/VMART/). Use the annual March 2015–March 2026 columns. Exclude interim and trailing periods.
2. Read Sales in whole ₹ crore from Profit & Loss. From Ratios, take Debtor Days, Inventory Days, Days Payable and Cash Conversion Cycle in whole days. The separate Working Capital Days row measures something different. Strip thousands separators and preserve displayed zeros. A rounded zero need not mean absolutely no receivables.
3. Check for 12 rows per retailer and no duplicate company-year pairs. Rebuild each cycle from components. All 36 observations are within one day of the published figure. The ratios themselves are supplied by Screener. Recomputing them independently would require balances and the exact denominator conventions.
4. Spot-check the revenue basis against [Avenue Supermarts' 2 May 2026 results](https://api.dmartindia.com/corporate/content/file/v1/2/R2aWBiIpiuD39xgfm4wrqQKc1777723315/Press%20release%20dated%202nd%20May%2C%202026.pdf#page=2). Standalone FY26 revenue of ₹66,968 crore and FY25 revenue of ₹57,790 crore agree with both rows. Using consolidated revenue would change the scenario values. The remaining series use the linked annual tables.

## Rebuild the analysis in Excel

The cash conversion cycle estimates how long a retailer funds goods before collecting the sale proceeds. Add time held in stock and time waiting for customers to pay. Subtract time funded by suppliers.

1. Import data.csv into A:G and save a workbook. Keep the original order by company, then oldest to newest year. A is ticker, B year, C sales, D debtor days, E inventory days, F payable days and G published cycle.
2. In H2 type `=D2+E2-F2`. In I2 type `=H2-G2`. Fill both down. Highlight `=ABS(I2)>1` using conditional formatting. If a row triggers, check the period and column mapping before using it.
3. Leave J:N empty on the first row of each company. In row 3, enter `=D3-D2`, `=E3-E2` and `=F2-F3` in J, K and L. In M enter `=SUM(J3:L3)` and compare it with `=H3-H2`. In N enter `=G3-G2`. Fill only within each retailer's FY16–26 rows. The sign in L is reversed because more supplier credit reduces the cycle.
4. Plot published cycle against fiscal year with a line for each retailer. For V-Mart FY26, make a waterfall from the FY25 starting cycle of 81, followed by 0, −24 and +16, ending at 73. Mark the starting and ending bars as totals.
5. In P2 enter 70% for assumed cost of goods sold as a fraction of sales. In P3 enter 3 for inventory days removed and in P4 enter 10% for annual borrowing cost. These are **illustrative assumptions**. None are reported company numbers.
6. In Q13 enter `=C13*$P$2*$P$3/365` for DMart's potential one-time cash release. In R13 enter `=Q13*$P$4` for the annual pre-tax interest avoided if the entire release repays interest-bearing debt for a full year. Copy to rows 25 and 37 for Trent and V-Mart. Keep full precision until display.
7. Re-run at cost shares of 60%, 70% and 80%, cuts of 1, 3 and 5 days, and rates of 8%, 10% and 12%. The Python version writes all 3 × 3 × 3 combinations per retailer. Filter scenarios.csv at the central inputs to check your results.

| Central illustration, FY26 sales | One-time cash freed, ₹ crore | Conditional annual interest avoided, ₹ crore |
|---|---:|---:|
| DMart | 385.30 | 38.53 |
| Trent | 113.35 | 11.33 |
| V-Mart | 21.80 | 2.18 |

For V-Mart, ₹3,789 crore × 70% ÷ 365 gives approximately ₹7.27 crore of cost per day. Removing three days frees about ₹21.80 crore. Reducing stock is a balance-sheet change. The interest effect depends on actual debt, timing and rates. If the business keeps the cash idle and repays nothing, borrowing costs may stay unchanged. The scenario assumes constant sales and service quality. Use verified cost of goods sold and financing terms before making a budget commitment.

## How to test the proposal

Match similar stores by category mix and sales. Reduce reorder quantities only for slow-moving items in the pilot group and retain normal orders in the comparison group. Track in-stock availability, lost sales, markdowns, gross profit and average stock through a full replenishment cycle. Pause if the margin lost from stockouts outweighs the carrying-cost benefit. This is a proposed test. The public data contain no store-level outcomes.

## Interview practice

**Short answer to rehearse after rebuilding** — “I looked at twelve years of standalone data for three retailers. At V-Mart I initially saw a 24-day inventory improvement. Once I included supplier credit, the cash cycle improved by eight days. I then priced a three-day inventory pilot at roughly ₹22 crore of cash under an explicit cost assumption. I would validate the cost base and watch stockouts before recommending a rollout.”

**Why use cost instead of sales?** Inventory is carried at cost. Using the selling price also counts the margin and overstates the release. Customer receivables would normally use credit sales. Supplier days may use purchases, so multiplying the entire cycle change by daily sales is unsafe.

**What this teaches** — working-capital mechanics, Excel references, annual change analysis, sensitivity tables and control design. The key habit is to separate the change in days, the estimated cash impact and the eventual effect on earnings.

## Independent practice

**Skills to build** — Working capital, day counts and sensitivity tables.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python analysis.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Cut stock by three days and vary cost of sales. Explain why released cash differs from annual savings.

**Learning check.** Which part of the cash cycle offset the inventory improvement? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
