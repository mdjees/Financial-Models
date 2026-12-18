# How does Britannia earn a higher return with a lower margin?

**Equity research • Intermediate to advanced • Excel and Python**

A screen for high profit margins would put Britannia last among these four companies in FY26. A screen for return on equity (ROE) would put it first. Before using either screen to shortlist businesses, I wanted to know what changed the ranking.

| March 2026 | Net margin | Sales / average assets | Average assets / average equity | ROE proxy |
|---|---:|---:|---:|---:|
| Britannia Industries | 13.25% | 2.06× | 1.96× | 53.63% |
| Hindustan Unilever | 23.36% | 0.81× | 1.63× | 30.69% |
| ITC | 26.65% | 0.87× | 1.27× | 29.49% |
| Dabur India | 14.17% | 0.78× | 1.52× | 16.82% |

Britannia generated just over ₹2 of sales for every ₹1 of average assets. Its equity also supported more assets per rupee than any other company here. That second advantage needs investigation. The multiplier includes trade credit and other liabilities. It cannot tell us on its own how much the business borrowed.

**What changed inside Britannia?** From FY25 to FY26, ROE rose from 52.50% to 53.63%. Replacing margin first added 4.79 percentage points, then turnover added 1.69 and a smaller multiplier took away 5.36. Rounding explains the small difference when adding the displayed numbers. The final increase hides an improvement in margin and turnover. I would review supplier terms, dividends and asset investment before projecting the return forward.

## Reproduce the evidence

[Input data](data.csv) · [Python analysis](analysis.py) · [Annual results](results.csv)

Run `python analysis.py` in this directory with Python 3.8+ and no extra packages. It rewrites results.csv. Ratios are decimals, so 0.25 means 25%. Columns ending in _pp are already percentage points.

The input is a structured extract of Screener's **consolidated** annual tables for [Hindustan Unilever](https://www.screener.in/company/HINDUNILVR/consolidated/), [Britannia](https://www.screener.in/company/BRITANNIA/consolidated/), [Dabur](https://www.screener.in/company/DABUR/consolidated/) and [ITC](https://www.screener.in/company/ITC/consolidated/). Use March 2015 through March 2026, excluding interim columns and trailing twelve months. Each observation uses whole ₹ crore as displayed. FY15 supplies the opening balances for FY16. Keeping the same March year-end avoids mixing different reporting periods.

1. In Profit & Loss collect Sales, Interest, Profit before tax and Net Profit. In Balance Sheet collect Equity Capital, Reserves, Total Assets and Total Liabilities. Remove thousands separators. Preserve zero values.
2. Confirm 12 years per company and one row per company-year. The site's Total Liabilities includes equity, so it should balance to Total Assets. All 48 rows pass. This detects some copying errors but cannot validate earnings.
3. Check against [Britannia's FY26 consolidated results, page 19](https://nsearchives.nseindia.com/corporate/BRITANNIA1_07052026204613_Outcome.pdf#page=19). Revenue of ₹19,151.59 crore and ₹17,942.67 crore rounds to 19,152 and 17,943 for FY26 and FY25. FY26 pre-tax profit rounds from 3,288.78 to 3,289. These are spot checks. The other inputs come from the linked tables.
4. Investigate outliers. ITC's FY25 ROE proxy reached 48.50%. Its [consolidated notes, page 312](https://itcportal.com/content/dam/itc-corporate/pdfs/report-and-accounts/ITC-Report-and-Accounts-2025.pdf#page=312) identify an exceptional ₹15,128.81 crore hotels demerger gain. Keep the reported series intact. An adjusted series would require the relevant tax and discontinued-operation details.

## Build it yourself in Excel

Start with the basics of the income statement and balance sheet. Profit accumulates during a year. Assets and equity are measured at a point in time. Averaging opening and closing balances approximates the resources available during the year.

1. Import data.csv into A:J in its original order, save as an Excel workbook and keep company rows together in ascending year order. A is ticker, B year, C sales, D interest, E pre-tax profit, F net profit, G equity capital, H reserves, I assets and J the balance check total.
2. In K2 enter `=G2+H2` for ending equity and fill to the bottom. In L2 enter `=I2-J2` and confirm every result is zero.
3. Leave M:W blank on each company's FY15 line. Start with row 3. Fill the following formulas only within each company's FY16–26 rows. Check that the prior row has the same ticker and a year exactly one lower.

| Column | Formula | Interpretation |
|---|---|---|
| M | `=AVERAGE(I2:I3)` | Average assets |
| N | `=AVERAGE(K2:K3)` | Average equity |
| O | `=F3/C3` | Margin retained from sales |
| P | `=C3/M3` | Asset turnover |
| Q | `=M3/N3` | Equity multiplier |
| R | `=O3*P3*Q3` | Three-factor ROE |
| S | `=F3/E3` | Profit retained after tax |
| T | `=E3/(E3+D3)` | Interest retention |
| U | `=(E3+D3)/C3` | Pre-interest, pre-tax margin |
| V | `=S3*T3*U3*P3*Q3` | Five-factor ROE |
| W | `=MAX(ABS(R3-F3/N3),ABS(V3-F3/N3))` | Largest error against direct ROE |

4. Format O, R:V as percentages. Keep unrounded values in all formulas. Filter for errors in W above 0.00000001. All 44 checks should pass. For Britannia FY26, average assets are (8,837 + 9,730) / 2 = 9,283.5 and average equity is (4,356 + 5,106) / 2 = 4,731. Divide net profit 2,537 by 4,731 to check the answer independently.
5. Starting with FY17 in row 4, calculate the annual change in three pieces. Put `=100*(O4-O3)*P3*Q3` in X, `=100*O4*(P4-P3)*Q3` in Y and `=100*O4*P4*(Q4-Q3)` in Z. Repeat only for FY17–26 within each company. Check that their sum equals `=100*(R4-R3)`. Interactions go to the factor replaced later. Changing the sequence changes the allocations while preserving the total.
6. Plot year against ROE with one line per company. For a second chart, select Britannia's last three contributions and insert a waterfall chart. Explain which change offsets the others before looking at the total.

**Limits.** Equity capital plus reserves and consolidated net profit give a reproducible proxy. For parent-shareholder ROE, match profit attributable to owners with equity attributable to owners in the filings. Pre-tax profit plus interest includes other income and exceptional items. It is a convenient bridge, not a pure operating measure. These businesses also have different product mixes. A high ROE alone is insufficient for a valuation conclusion.

## Interview practice

**A short answer to rehearse after rebuilding** — “I compared four Indian consumer companies to see what was behind their returns. Britannia was the interesting one. Its margin was the lowest, yet its asset turnover was above two times. I checked the calculation against net profit divided by average equity, then split the annual change into drivers. The smaller multiplier offset much of the margin improvement. I would look at the financing mix and payout policy next.”

**If asked why use five factors** — The three-factor version tells me whether margin matters. The five-factor version helps me ask whether taxes, interest or the profit earned before those items explain the margin movement.

**Skills to demonstrate** — reading financial statements, matching flow and stock measures, checking identities, interpreting percentage points and reading exceptional-item disclosures. The lesson worth retaining is that a ratio can be mathematically correct and still be a poor forecast.

## Independent practice

**Skills to build** — Financial statement mapping, average balances and factor decomposition.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python analysis.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Recalculate the FY26 ranking with every equity multiplier set to one. Which differences remain?

**Learning check.** Why can a firm with a lower margin lead on ROE? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
