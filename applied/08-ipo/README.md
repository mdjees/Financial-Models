# 08 · Do heavily subscribed IPOs finish their first day higher?

**Research analyst · Intermediate**  
A capital markets team wants to know whether demand is useful when screening large Indian new issues. The answer changes with the question. Demand separated two broad groups in this sample. It did much less to rank the hottest deals against one another.

| Subscription group | Observations | Median demand | Median offer-to-close return | Rank correlation |
|---|---:|---:|---:|---:|
| Lower half | 9 | 2.2× | 2% | 0.483 |
| Upper half | 9 | 50.0× | 43% | 0.167 |
| Combined | 18 | 6.7× | 15% | 0.731 |

Emcure attracted 68.5× demand and closed up 35%. Bajaj Housing attracted 50× and closed up 136%. A decision to rank the deals solely by demand would have put those two in the wrong order. The narrow range and nine observations in each half also make subgroup correlations noisy.

## Evidence and scope

[Motilal Oswal, India Strategy, December 2024, Exhibit 34](https://images.assettype.com/bloombergquint/2024-12-20/jnzlbxk4/Motilal_Oswal_India_Strategy__Fundraising.pdf#page=20) supplies the 20 observations in [data.csv](data.csv). Search for Exhibit 34 and use its first main-board table. The size criterion avoids deliberately selecting the winners. The source is a December snapshot of large deals, so the results cannot represent the entire year or smaller offerings. Abbreviated company labels follow the exhibit.

The CSV retains the issue closing date, issue size in ₹ billion, subscription multiple, offer and listing-day closing prices in ₹, and the publisher's percentage return in whole points. A subscription multiple of 2 indicates bids for twice the shares on offer under the source's definition. It says little about any particular investor's allocation. The date is when bidding closed. The price is the closing price on the first trading day. Ignore the separate current market price column.

[Business Standard's coverage](https://www.business-standard.com/markets/news/bajaj-housing-shares-hit-10-upper-circuit-a-day-after-bumper-listing-124091700165_1.html) independently reports the ₹165 Bajaj close. Its text gives 137%, while ₹165 on ₹70 works out to 135.71%. The exhibit's 136% is consistent with those displayed prices. Only this price was checked against a second publisher.

## Rebuild from a blank sheet

Skills to practise include missing-value handling, unit checks, percent changes, medians, average ranks and sensitivity testing. A spreadsheet and Python 3.10+ suffice.

1. Enter the seven CSV fields in columns A–G. Keep the original order as a source tab. Check for duplicate names with `=COUNTIF(A:A,A2)` and confirm each occurs once. Preserve blank prices for Vishal Mega Mart and Sai Life. A missing price carries no information about the return.
2. On a second tab, copy only observations with both first close and reported return. Expect 18 records in rows 2–19. Keep Niva Bupa's actual zero. Confirm one row represents one issue.
3. In H2 calculate `=100*(F2/E2-1)`. Leave the format numeric because the answer is in percentage points. Copy down. Compare H against G using `=ABS(H2-G2)<=0.5+50/E2`. This allows a half-point of return rounding plus half a rupee of close rounding. A ₹1 move matters much more on a ₹30 offer than a ₹1,960 offer. Use column G as the headline measure for consistency.
4. Compute `=MEDIAN(D2:D19)` to get 6.7×. Sort the entire table by D ascending. Compare `=MEDIAN(G2:G10)` with `=MEDIAN(G11:G19)`. The difference is 41 percentage points. The split describes the sample after the fact.
5. In I2 enter `=RANK.AVG(D2,$D$2:$D$19,1)`. In J2 use the same formula for G. Copy down. Two 17% returns should share a rank. `=CORREL(I2:I19,J2:J19)` is Spearman's rho. It measures whether the orderings move together, without assuming each extra turn of demand has the same effect. Plot D against G on an XY scatter chart and label the largest gain.
6. Recompute ranks inside each subsample. Dropping Bajaj leaves 0.719. Dropping the infrastructure trust alone gives 0.724. Switching to returns calculated from displayed prices gives 0.740. Each change is applied independently to the original sample.
7. Save the original tab as data.csv with the supplied headers. From this folder run `python3 run.py`. Compare [results.csv](results.csv) for individual observations and [sensitivity.csv](sensitivity.csv) for every scenario. Investigate failed checks before changing any inputs.

## Interview rehearsal

**How would you explain this in 30 seconds?**

“I started with the largest issues by size because a leaderboard of top listing gains would bias the exercise. Two returns were unavailable. Across the other eighteen, the higher-demand half had a median 43% gain compared with 2%. Then I asked if the result relied on Bajaj. After taking it out, the rank correlation was still about 0.72. I'd use demand as a starting point for questions about pricing.”

**Could you have earned 43%?** That median assumes an allotment at offer price and valuation at the first close. Allocation odds, application timing, fees and the ability to trade at the close are missing. A test of a trading rule would need a threshold chosen before the issues and a later period held aside for evaluation.

**What did the check teach you?** A strong overall ordering can coexist with weak ordering within a selected group. Try redoing the analysis with every completed main-board equity issue, separate trusts, and compare similar issue sizes and sectors before generalising.

## Independent practice

**Skills to build** — Missing data, medians, rank correlation and outlier tests.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Drop the highest gain and compare rank correlations. Explain why allocation and return are different questions.

**Learning check.** Does demand tell us enough to rank new issues? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
