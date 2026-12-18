# Which churn forecast would have survived another year?

**Business analytics · T-Mobile US · Quarterly backtest**

A planning team needs a reference point for next quarter's postpaid phone churn. Should it reuse the latest number or look back to the same quarter last year? A single year gives a persuasive answer that falls apart in the next one.

| Evaluation window | Previous quarter MAE | Same quarter last year MAE |
|---|---:|---:|
| 2024 | 7.00 bp | **2.75 bp** |
| 2025 | **4.00 bp** | 7.00 bp |
| All eight forecasts | 5.50 bp | **4.875 bp** |

MAE means mean absolute error. Smaller is better. A basis point (bp) equals 0.01 percentage point.

**Planning decision.** Keep both lines on the review sheet. If the team selected the seasonal rule after 2024, its average miss in 2025 would be 3 bp worse than the simple recent-quarter rule. The combined seasonal advantage is only 0.625 bp across eight forecasts. That is thin evidence for a permanent choice.

The most instructive miss is Q4 2025. Monthly churn reached 1.02%, up from 0.89% in Q3 and 0.92% a year earlier. Both rules underestimated it. Management cited switching and seasonal patterns on page 5 of the 2025 factbook. The rates alone cannot separate their effects. For the next review, request switching activity by customer tenure and check for changes in the customer mix before changing retention spending.

## Source and scope

[data.csv](data.csv) contains twelve quarterly observations of **monthly postpaid phone churn**. T-Mobile US calculates monthly churn using deactivations divided by the average customer base and the number of months in the period. A 0.92 entry means 0.92% per month. It is neither a quarterly exit probability nor an individual risk score.

- [Q4 2024 Investor Factbook, page 20](https://investor.t-mobile.com/static-files/f258b3a4-39a2-468a-85ee-82377204abc9#page=20) supplies the 2023 and 2024 quarters.
- [Q4 2025 Investor Factbook, pages 5 and 20](https://investor.t-mobile.com/static-files/1406144f-0b24-4516-a6e4-c485390a0355#page=20) supplies 2025 and repeats the four 2024 observations. All four agree. Page 5 also confirms the final five plotted values.
- [2025 Form 10-K, Churn](https://investor.t-mobile.com/static-files/2aea9b10-c0a2-40ac-b24a-0f9162e8aace#page=43) gives the company's metric definition.

These are published historical figures. This is a retrospective comparison using the reported series. It assumes the previous quarter's figure is known when estimating the next one. Results releases come after quarter-end, so a planning forecast needed before the quarter starts would have to use older data.

## Rebuild the backtest

You need spreadsheet references, absolute values, percentages and chronological ordering. The Python version uses only the standard library.

1. In a blank sheet put quarter in A and monthly churn in B. Enter 2023Q1 through 2025Q4 in chronological order on rows 2–13. Copy only the postpaid phone churn row from the factbooks. Exclude prepaid, annual figures and the repeated 2024 observations.
2. Enter ordinary numbers such as 0.89, matching the CSV. In C2 use `=ROUND(B2*100,0)` to get 89 bp and fill down. If you typed 0.89% into a percentage-formatted cell instead, multiply by 10,000.
3. Keep 2023 as starting history. For 2024Q1, row 6, put `=C5` in D6 and `=C2` in E6. These are the previous quarter and same quarter last year. Fill down. Neither formula may look at the current actual or any later row.
4. In F6 and G6 calculate `=C6-D6` and `=C6-E6`. Positive means the actual was higher than predicted. For the first row you should get −10 and −3 bp.
5. Enter `=ABS(F6)` and `=ABS(G6)` in H6 and I6. Fill all formulas through row 13. Absolute values prevent an overestimate from cancelling an underestimate.
6. Average H6:H9 and I6:I9. Choose a rule using only those four errors. Now reveal rows 10–13. Each new prediction can use earlier actuals as they become available. The rule itself stays fixed.
7. Average H10:H13 and I10:I13 separately, then repeat for rows 6–13. Look at the last line before explaining the averages. The recent rule missed by only 1 bp in each of the first three 2025 quarters and by 13 bp in the last.
8. Run `python run.py` in this directory and compare [results.csv](results.csv) to A and C through I. Change one **forecast formula** in a copy, keep actuals intact and see whether the advantage survives another time window once more comparable reports become available.

## Interview practice

> The business question was which churn assumption to put in a quarterly plan. I compared two rules using only earlier observations. The seasonal rule looked strong in 2024, but the next year's result reversed. The most useful finding was the miss both rules shared in Q4. That's where I'd start asking about switching and customer mix.

**Why skip a machine learning model?** Twelve company-level points provide very little information for fitting and validating extra parameters. They also cannot identify which customers might leave.

**What did the exercise teach?** A forecast can win on the overall average and still fail in the period that matters for planning. Keep the dated errors alongside the headline score. An analyst should be able to point to the quarter that changed the conclusion.

## Independent practice

**Skills to build** — Time-series lags, basis points and absolute error.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Replace absolute errors with signed errors. Identify cases where opposite misses cancel.

**Learning check.** Why should a forecast be checked on a later year? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
