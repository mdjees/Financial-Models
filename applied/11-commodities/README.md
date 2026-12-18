# How much does the crude price tell us about paint margins?

**Equity research · India · March 2015 to March 2025 · Intermediate**

A planning team sees cheaper oil and wants to raise its margin forecast. Before changing the forecast, look at FY2025. The Indian crude basket cost **2.83% less** on average, yet operating margins fell at all three paint companies. The combined margin dropped from 19.22% to 16.53%.

The longer history helps explain why the shortcut is tempting. A sharp rise in crude often went with tighter margins. But one year carries a lot of weight in that conclusion.

| Comparison | Annual pairs | Correlation | Fitted margin difference per 10 percentage points higher oil growth |
|---|---:|---:|---:|
| Same financial year | 10 | −0.77 | −0.58 pp |
| Same year, excluding FY2022 | 9 | −0.49 | −0.36 pp |
| Previous year's oil change vs current margin change | 9 | +0.38 | +0.27 pp |

The last column is a line fitted through historical changes with an intercept. It describes differences between observations. It cannot tell us the impact of changing the cost of a specific resin.

**Planning decision.** Keep crude in the monthly cost review. Before revising the budget, ask procurement for actual input prices and inventory cover, then compare selling prices and product mix. The starting point for that conversation is FY2022, when oil jumped 77.40% and margins shrank by 5.86 points at Asian Paints, 2.15 at Berger and 6.82 at Kansai. A common benchmark misses that variation.

## Inputs and checks

[Source extract](data.csv) · [Annual calculations](annual.csv) · [Company comparisons](results.csv) · [Python](run.py)

- The [Ministry of Petroleum and Natural Gas response to Lok Sabha question 43](https://sansad.in/getFile/loksabhaquestions/annex/187/AU43_KocyKN.pdf?source=pqals#page=2), 29 January 2026, Annexure I, gives the average Indian Basket price in rupees per barrel. Use FY2014–15 through FY2024–25. The adjacent retail fuel series has different units.
- Consolidated annual profit and loss tables from Screener for [Asian Paints](https://www.screener.in/company/ASIANPAINT/consolidated/#profit-loss), [Berger Paints India](https://www.screener.in/company/BERGEPAINT/consolidated/#profit-loss) and [Kansai Nerolac](https://www.screener.in/company/KANSAINER/consolidated/#profit-loss) supply sales and operating profit in whole ₹ crore plus displayed whole-percent operating margins. The CSV contains selected table values for the overlapping years. Ignore quarterly columns and trailing totals.
- Operating profit follows the data provider's definition. Consolidated results include other activities and overseas exposures. The Indian basket price proxies input pressure. It does not measure each firm's purchase costs. Changing company weights can move the pooled margin even without a change in individual margins.

## Build it from an empty spreadsheet

Practice fiscal-year matching, ratio construction, weighted aggregation, first differences, correlation and sensitivity analysis. A calculator and basic spreadsheet formulas are enough to start.

1. Put the CSV headers in row 1 of an empty sheet. Copy one row per March year-end from the sources. FY2014–15 becomes 2015. Convert comma-formatted amounts to numbers. Expect 11 rows of data, three firms per row and no duplicated years.
2. In L2 calculate Asian's margin with `=100*D2/C2`. Use `=100*G2/F2` and `=100*J2/I2` in M2 and N2. Fill down. Compare each to E, H and K within 0.51 points for reporting precision. Keep the calculated decimals for the analysis.
3. In O2 enter `=100*SUM(D2,G2,J2)/SUM(C2,F2,I2)`. This treats each rupee of sales equally. In FY2015 the three companies earned ₹3,205 crore on ₹21,290 crore of sales, or 15.05%. Confirm each year's pooled margin lies between the lowest and highest company margin.
4. In P3 use `=100*(B3/B2-1)` and in Q3 use `=O3-O2`. Fill through row 12. A relative change makes sense for the oil price. A difference in percentage points is easier to read for margins. Leave the first change blank.
5. Plot P against Q as a scatter chart. Label the largest absolute oil move. Calculate `=CORREL(P3:P12,Q3:Q12)` and `=10*SLOPE(Q3:Q12,P3:P12)`. The second function takes the dependent variable first.
6. Copy the ten pairs to another sheet, remove the FY2022 pair and repeat. Simply hiding a row may leave it in the formula. Keep FY2023's originally calculated change so it still compares with FY2022.
7. Test timing with `=CORREL(P3:P11,Q4:Q12)`. That pairs FY2016 oil with FY2017 margins and so on. Repeat using changes from L, M and N for each firm. Compare with [results.csv](results.csv).
8. Run `python run.py` in this folder with Python 3.10 or newer. It validates 33 reported margins and rewrites both output files. Inputs use numbers such as 16 for 16%. Formatting those cells as spreadsheet percentages would scale them twice.

## Interview practice

**How would you explain it in 40 seconds?** After rebuilding the model, try this in your own words.

> I wanted to know whether cheaper oil was a good reason to raise a paint company's margin forecast. I matched three consolidated profit and loss statements to Indian crude prices and pooled profits and sales. The relationship looked strong until I tested how much FY2022 mattered. Removing that year took the correlation from −0.77 to −0.49. In FY2025, margins actually fell alongside oil. I'd check what the firms paid for inputs and what they charged customers before changing the forecast.

**Could this measure pricing power?** The data cannot separate selling price, volume, product mix, inventory timing or overhead absorption. To estimate pass-through, collect quarterly realised prices per comparable unit and input costs per unit, then compare the timing of both changes.

**What is worth remembering?** An extreme observation can be real and still dominate a fitted line. Keep it in the main analysis and show how the conclusion changes without it.

## Independent practice

**Skills to build** — Weighted margins, annual changes and correlation.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Contrast combined margin with the simple average of three margins. Explain which gives more weight to large firms.

**Learning check.** How much does one extreme year drive the result? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
