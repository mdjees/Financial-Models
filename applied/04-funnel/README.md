# How many shoppers actually came back to buy?

**Data analysis · Retailrocket · Funnel measurement**

A product manager wants a cart abandonment number. The dashboard has 69,332 cart events and 22,457 transaction events. Dividing one by the other looks convenient. It could also give a team the wrong target.

## What the evidence supports

| Activity | Event rows | Distinct visitor IDs | Reach among all IDs |
|---|---:|---:|---:|
| Viewed an item | 2,664,312 | 1,404,179 | 99.76% |
| Added an item to cart | 69,332 | 37,722 | 2.68% |
| Recorded a transaction | 22,457 | 11,719 | 0.83% |

Even if every buyer belonged to the cart group, **at least 26,003 cart IDs** would still lack a recorded purchase. At most 31.07% of cart IDs could have purchased after adding to cart. The exact sequence is unknown from these totals. Some visitors may have bought before adding another product, or after tracking ended.

My recommendation is to report reach immediately and hold off on setting a cart recovery target. First link the events by ID and time. Then define a fixed follow-up period and exclude visitors whose observation ended too soon. A reminder experiment would need consent, random assignment and a control group to measure how many people would have returned anyway.

## Data trail

- [Retailrocket on Kaggle](https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset) hosts the underlying anonymized retail log. The optional exercise uses events.csv.
- [Case Recommender documentation](https://github.com/caserec/Datasets-for-Recommender-Systems/blob/master/Processed%20Datasets/RetailrocketEcommerce/README.md) gives the **original** 4.5-month universe of 1,407,580 visitor IDs and all three event counts. Ignore the processed subset.
- [RUCAIBox summary](https://github.com/RUCAIBox/RecSysDatasets/blob/master/dataset_info/Retailrocket/README.md) provides the users, items and interactions for each activity. Rows 1, 3 and 5 retain repeated activity. The event counts agree with the other summary.
- [data.csv](data.csv) contains these three aggregate rows. The script keeps the all-visitor denominator separately because visitors can appear in several groups. The raw log is excluded. [results.csv](results.csv) reproduces the reach analysis.

## Rebuild from a blank sheet

You need percentages, distinct counts, set overlap and basic CSV handling. Python 3 requires no extra packages.

1. Make columns A through D for activity, event rows, distinct visitor IDs and distinct items. Copy the three original rows, observing that the source table lists users before interactions. Put 1407580 in H1.
2. Sum B2 through B4. Stop if the answer differs from 2,756,101. Check that each event count is at least its user count. Never add column C to estimate the audience.
3. In E2 enter `=C2/$H$1`, format as a percentage and fill down. For a quick check subtract C2 from H1. Exactly 3,401 IDs have no recorded view. That alone makes a perfectly nested funnel suspect.
4. In F2 enter `=B2/C2` and fill down. The average buyer generates about 1.92 transaction rows. Counting these rows as separate buyers would almost double the apparent audience.
5. In G2 use `=B2/SUM($B$2:$B$4)` and format as a percentage. Fill down. G measures the mix of events and sums to 100%. E measures reach and can sum to more.
6. Calculate `=C3-C4` and `=C4/C3`. Sketch two overlapping circles for carts and buyers. Slide the smaller circle completely inside the larger. That is the most generous possible assumption about overlap, which explains the bound.
7. Run `python run.py` inside this folder. Compare the saved CSV to E through G. The CSV expresses percentages as numbers out of 100.

**Optional event-level extension.** Download the original log and run `python run.py events.csv`. The optional path was not run on the full log for this case. It checks row counts, collects cart IDs, looks up each ID's first view and last transaction, and searches for any cart strictly between the two. Equal timestamps do not establish order. This allows different products and visits over the entire window. For a same-product study, group by visitor and item together and define a return window before counting.

## Interview practice

> I checked whether the dashboard actually answered the team's question. I found 37,722 cart visitors but only 11,719 buyers. Even the most generous overlap leaves 26,003 cart visitors without a recorded purchase. I'd share that minimum and show exactly what event data we'd need to calculate a true conversion rate.

**Why can't we call those 26,003 lost sales?** An ID may represent casual browsing, multiple visits or someone who buys outside the tracking window. Purchase intent, price and incremental revenue are all missing.

**Learning checkpoint.** Explain to a colleague why 0.83% and 31.07% answer different questions. The first is observed buyer reach across all IDs. The second is a ceiling among cart IDs, conditional on an overlap we cannot see.

## Independent practice

**Skills to build** — Distinct counts, intersections and measurement bias.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Draw two overlapping circles for carts and buyers. Change the overlap without changing either count.

**Learning check.** What can totals prove when individual journeys are missing? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
