# 09 · What changed behind Infosys's cash conversion?

**Financial analyst · Intermediate to advanced**  
An analyst reviewing five Indian IT companies needs to decide which cash flow statement deserves a closer read. Infosys looked unremarkable on a three-year screen. Opening up that average revealed two years of operating cash below profit followed by a sharp reversal.

| Consolidated company | FY23–24 combined cash / profit | FY25 alone | FY23–25 combined | Years below 1× |
|---|---:|---:|---:|---:|
| TCS | 0.976× | 1.002× | 0.986× | 2 |
| Infosys | 0.947× | 1.334× | 1.081× | 2 |
| HCL Technologies | 1.324× | 1.279× | 1.308× | 0 |
| Wipro | 1.365× | 1.282× | 1.334× | 0 |
| Tech Mahindra | 1.647× | 1.361× | 1.541× | 0 |

**The finding worth taking to a meeting**  
Infosys generated ₹10,484 crore more operating cash in FY25 than FY24. The change in the other liabilities and provisions line contributed ₹3,656 crore. Lower cash tax payments added ₹3,629 crore. Together those movements account for 69.5% of the improvement in the cash flow reconciliation. Profit rose only ₹502 crore. Before carrying the higher conversion into a forecast, investigate tax settlements and the timing of liability payments. The reconciliation alone cannot establish whether the improvement will repeat.

## Inputs and source checks

[data.csv](data.csv) contains annual consolidated figures in ₹ crore extracted from Screener's annual profit and loss, balance sheet and cash flow tables for [TCS](https://www.screener.in/company/TCS/consolidated/), [Infosys](https://www.screener.in/company/INFY/consolidated/), [HCL Technologies](https://www.screener.in/company/HCLTECH/consolidated/), [Wipro](https://www.screener.in/company/WIPRO/consolidated/) and [Tech Mahindra](https://www.screener.in/company/TECHM/consolidated/). This is a selected peer group. March 2022 supplies opening assets. The analysis covers years ending March 2023, 2024 and 2025. Use the fixed extract to reproduce these results because online tables can change.

[Infosys's FY25 consolidated financial statements](https://www.infosys.com/investors/reports-filings/annual-report/annual/documents/2024-25/consolidated.pdf#page=20) provide an independent check of FY24 and FY25 profits and operating cash and all 16 signed rows in [infosys.csv](infosys.csv). Find the consolidated cash flow statement. Both years reconcile to the peer extract. Other firms' figures come from the aggregator and have not been reconciled against every filing.

## Build it yourself

Practise reading consolidated accounts, linking adjacent years, comparing ratios, using conditional sums and reconciling indirect cash flows. You can start entirely in a spreadsheet.

1. Set up columns A–E for ticker, March year, group net profit, operating cash flow and total assets. Copy the annual Net Profit, Cash from Operating Activity and Total Assets rows. Keep years in ascending order within each company. Exclude quarterly figures, trailing periods and profit attributable only to owners. Check for five companies with four distinct March years apiece.
2. On the first TCS FY23 row, use `=D3/C3` for conversion and `=C3-D3` for the accrual proxy. A ratio of 1 means a rupee of operating cash for every rupee of reported profit. With zero or negative profit the ratio can mislead, so inspect absolute differences instead.
3. Calculate average assets as `=AVERAGE(E2:E3)`. Divide the accrual proxy by this average and format as a percentage. For TCS FY23 the gap is ₹338 crore on ₹141,891.5 crore of average assets, about 0.24%. Repeat for FY23–25 only. Never average balances across a ticker boundary.
4. For TCS, compute `=SUM(D3:D5)/SUM(C3:C5)`. Repeat per firm. Summing first weights the years by profit. A simple average gives a low-profit year equal influence. Count years below 1× with `=COUNTIF(F3:F5,"<1")` if conversion sits in F. Compare the first two years together with the third alone.
5. Inspect the biggest ratio before naming a winner. Tech Mahindra's FY24 conversion reached 2.66×. Profit fell from ₹4,857 crore to ₹2,397 crore while operating cash rose from ₹5,572 crore to ₹6,376 crore. The shrinking denominator amplifies the ratio.
6. Open the Infosys filing. On a new sheet enter the signed reconciliation from profit through cash taxes, with FY24 in B and FY25 in C. Record parentheses as negatives and omit subtotals to prevent double counting. Sum rows 2–17. The totals should equal ₹25,210 crore and ₹35,694 crore.
7. In D2 use `=C2-B2`. Copy down, then calculate each contribution with `=D2/SUM($D$2:$D$17)`. Sort by change, keeping all columns together. Cash taxes moved from −9,231 to −5,602, so the effect on cash is positive. Distinguish this cash payment from the tax expense added back higher in the reconciliation.
8. Run `python3 run.py` from this directory using Python 3.10+ with no extra packages. Match [annual.csv](annual.csv), [results.csv](results.csv) and [bridge.csv](bridge.csv) to the three worksheets. The script checks unique periods, valid denominators and both annual cash sums against the separate input. If a check fails, start with signs, units and year order.

## Interview rehearsal

**What did you learn from the screen?**

“I was interested in whether earnings translated into cash. Infosys had more cash than profit over three years, but the first two years together were below one. I traced the change through the audited cash flow statement. Two lines, cash taxes and other liabilities including provisions, explained nearly 70% of the increase. I'd want to know when those liabilities settle before extrapolating the improvement.”

**Why use average assets?** Profit and cash flow span the year. A two-date average better represents the assets used during that year than a single closing balance, although acquisitions during the year can still distort it.

**Does TCS below one imply weak accounting?** Its cumulative shortfall was ₹1,988 crore against ₹137,199 crore of profit. Check customer collections, tax timing, non-cash expenses and income classified outside operations before interpreting that gap. Operating cash also excludes capital spending. A follow-up on distributable cash would need a separate investment schedule.

## Independent practice

**Skills to build** — Cash flow reconciliation, accruals and multi-year ratios.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Find the two largest positive contributors in the cash bridge. Discuss which may reverse.

**Learning check.** What made Infosys cash conversion recover? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
