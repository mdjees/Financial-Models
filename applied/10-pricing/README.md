# Would a 2% price increase lift ice cream revenue?

**Pricing research · Intermediate to advanced · Historical case**

A price-only model says revenue would fall. Add temperature and income and the answer flips. The most useful result comes from setting aside six periods and asking how well each model travels.

| Model | Price elasticity, first 24 periods | Price elasticity, all 30 | Mean absolute error on last six, pints per person |
|---|---:|---:|---:|
| Price alone | +0.688 | −1.369 | 0.0855 |
| Income and temperature | — | — | 0.0556 |
| All three | +0.808 | −0.626 | 0.0750 |

**Decision** • I would pause a broad price increase. The adjusted relationship changes sign when the final six observations enter the sample. Even the model without price predicts those six periods more closely on average. That weakens the business case for relying on a single elasticity estimate.

## Where the figures came from

[University of Bologna's ice cream table](https://www.dm.unibo.it/~simoncin/IceCream.html) cites Kadiyala (1970), *Econometrica* 38, 97–117. [data.csv](data.csv) extracts the first five fields of the 30 four-week observations spanning March 1951 to July 1953. The columns are sequential period, consumption in pints per person, dollars per pint, weekly family income in dollars and mean temperature in °F. The two supplementary columns are excluded. [Ecdat documentation](https://teachingdatascience.github.io/Rdatasets/doc/Ecdat/Icecream.html) provides a second reference for the series and units. [PreferredAI's reduced table](https://github.com/PreferredAI/csvpl/blob/master/data/icecream.csv) also reports consumption of 0.386 and 0.548 at the endpoints, with temperatures converted to Celsius.

This is an exercise in judging historical evidence. The estimated response cannot be transferred directly to current shoppers.

## Build it from scratch

You will practice natural logarithms, multiple regression, chronological testing, error measurement and revenue scenarios. A basic understanding of percentages and spreadsheet references is enough to start.

1. Open the CSV in a blank workbook. Check for periods 1–30 in order, no missing values and strictly positive price, consumption and income. The lowest and highest prices are $0.260 and $0.292. A narrow range makes it difficult to separate a price effect from other changes.
2. Keep the original columns A–E. In F2, G2 and H2 enter `=LN(B2)`, `=LN(C2)` and `=LN(D2)`. Put `=E2` in I2 and fill all four down through row 31. Logging both price and consumption lets their slope describe the approximate percentage change in consumption associated with a 1% price increase, holding other included factors fixed. Temperature stays in degrees.
3. Reserve rows 26–31. In Excel enter `=LINEST(F2:F25,G2:I25,TRUE,FALSE)` in K2 and leave four cells clear horizontally. The returned coefficients are in reverse feature order. K2 is temperature, L2 is log income, M2 is log price and N2 is the intercept. The fitted line minimizes the sum of squared errors in log consumption. M2 should be about +0.808.
4. For period 25, use `=EXP($N$2+$M$2*G26+$L$2*H26+$K$2*I26)` in O26. This returns 0.2922 pints per person against 0.309 observed. Enter `=ABS(B26-O26)` in P26. Fill through row 31 and average P26:P31. Expect 0.0750. Exponentiating the fitted log gives a geometric prediction, with no correction for retransformation bias.
5. On separate sheet copies repeat with G2:G25 alone and H2:I25 alone. Rebuild each prediction formula using only the returned coefficients. Compare your six predictions to [holdout.csv](holdout.csv). Chart the actual and three fitted lines against period. In period 30 all three miss the consumption spike. The test uses observed weather and income in those periods, so it measures prediction conditional on known inputs. A true advance forecast would also need forecasts for those inputs.
6. Refit each model on rows 2–31 for descriptive estimates. Keep the earlier test scores intact. The full model explains about 74% of the in-sample variation in logged consumption. Check the coefficient signs against [results.csv](results.csv). A good fit across all 30 periods can coexist with poor predictions on later dates.
7. Assume a price move from $0.270 to $0.2754, within the observed range. Holding income and weather fixed, the quantity change is `=1.02^(-0.626226)-1`, or −1.23%. Multiply the quantity ratio by the new price ratio to get revenue growth of `=1.02^(1-0.626226)-1`, or +0.74%. The price-only coefficient implies −0.73% revenue growth. Both are model scenarios. Profit would require cost data.
8. To reproduce everything in Python 3, open the folder in a terminal. Run `python -m pip install numpy` and then `python run.py`. [run.py](run.py) checks sequence, ranges, finite inputs and matrix rank, then rewrites both output tables. Empty coefficient fields mean that a feature was omitted.

## Interview practice

> I wanted to know if the price signal was reliable enough to support a decision. I estimated demand with and without weather and income, then tested each model on six later periods. The adjusted elasticity was negative on the full sample but positive on the earlier sample. The simpler weather and income model made the smallest test error. I would use this evidence to design a pricing experiment before changing prices widely.

**What could distort the coefficient?** Sellers might set prices in anticipation of hot weather. Promotions and seasonal habits are missing, consecutive observations may be correlated and six test periods give a fragile ranking. The comparison cannot identify a causal effect or establish that price is irrelevant.

**What would I do next?** Randomly assign comparable stores to keep prices unchanged or raise them by 2%, balance weather regions, and hold promotions constant. Track gross profit per store-week, stockouts and unit sales. Choose the test length and sample size from historical variability before looking at results.

**What did this teach me?** A coefficient can be easy to explain and difficult to trust. Dropping one predictor and testing on later dates gave me a practical way to challenge the recommendation.

## Independent practice

**Skills to build** — Logarithms, multiple regression and forecast validation.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python -m pip install numpy
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Compare the sign of the price coefficient before and after the holdout. Explain the role of temperature.

**Learning check.** Why hesitate to act on the full-sample elasticity? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
