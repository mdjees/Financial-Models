# Asian Paints | Linked three-statement scenarios

**Sales recovered, and margins drove a larger earnings rebound.** Consolidated revenue increased 4.95% in FY26, operating profit grew 11.56% and margin rose from 17.71% to 18.83%. Cash from operations climbed from ₹4,424 crore to ₹7,088 crore. Working capital days fell from 52 to 38 in the source series. Assuming that release repeats would risk overstating future cash generation.

### Model design

Annual consolidated figures in ₹ crore, March year-end. FY25 and FY26 are historical. Operating profit is the source’s pre-depreciation measure. Equity includes capital and reserves. Fixed assets include capital work in progress. The FY26 income bridge has ₹1 crore rounding tolerance.

| Scenario | Annual sales growth | Operating margin |
|---|---:|---:|
| Downside | 2% | 17% |
| Base | 6% | 19% |
| Upside | 10% | 21% |

The scenarios are analytical assumptions. Annual capital expenditure takes 5% of revenue, incremental working capital uses 15% of incremental revenue and depreciation takes 10% of opening fixed assets. Borrowings, investments, other liabilities and other income remain flat. Interest is 6% of debt, tax is 27% of positive pretax income, and dividends take 60% of positive earnings.

The forecast adds retained earnings to equity, rolls capital spending and depreciation into plant, and carries both working capital increases and net cash changes into other assets. This avoids inventing an opening cash amount inside the source’s aggregate. It cannot show a minimum cash balance. Each annual balance sheet must reconcile. No standalone valuation or share price is inferred.

## Reproduce

Run `python run.py` with Python 3.10+ in this folder. Uses the standard library. The script reads [inputs](inputs.csv), checks the calculations and overwrites [results](results.csv). Outputs retain up to four decimal places.

## Sources

[Screener, Asian Paints consolidated annual statements and ratios](https://www.screener.in/company/ASIANPAINT/consolidated/)
