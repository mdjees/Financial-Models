# Two fast-growing delivery networks, two very different loss profiles

**Competitive research · Indian quick commerce · March 2024 to March 2025 quarters**

Instamart added more stores in the March 2025 quarter, yet Blinkit added more order value. The interesting question is what each business gave up to grow. In both cases order counts rose and average basket values fell. The gap in adjusted losses per order widened.

| Q4 FY25 compared with Q3 FY25 | Blinkit | Instamart |
|---|---:|---:|
| Quarter-end store count | 1,301 | 1,021 |
| Net additions | 294 | 316 |
| Gross order value (GOV), ₹ crore | 9,421 | 4,670 |
| Sequential GOV growth | 20.81% | 19.53% |
| Order count effect, ₹ crore | +2,219.98 | +822.36 |
| Basket effect, ₹ crore | −595.14 | −62.02 |
| Rounding residual, ₹ crore | −1.84 | +2.66 |
| Change in GOV, ₹ crore | +1,623 | +763 |
| Adjusted EBITDA/order, prior → current | −₹9.34 → −₹12.56 | −₹78.96 → −₹94.81 |
| Adjusted EBITDA margin change | −57 bp | −319 bp |

**What to investigate next.** Request daily order counts by store opening month, delivery radius, discount spending per order and contribution after fulfillment. Compare locations of similar age in the same city. If losses narrow as each group matures, early underutilization becomes a more credible explanation. Persistent losses in mature stores would shift attention to pricing and delivery costs. Aggregate results cannot establish which mechanism drove the change.

## Evidence and scope

[data.csv](data.csv) is a hand-transcribed extract of five consecutive quarters per firm. Fiscal year ends in March. The sample ends in FY25 to keep both series on a common historical reporting basis. This is a time-specific case study.

- Rows 2–6 come from [Eternal, Q4 FY25 shareholder letter](https://b.zmtcdn.com/investor-relations/5a5c715ad35c69eba81d873ff63d3ab4_1746096532.pdf). Search for Quick commerce, Financial metrics and Operating metrics. Check Q2 in the management discussion for net openings and losses.
- Rows 7–11 come from [Swiggy, Q4 FY25 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2025/05/Q4-FY2025-Shareholder-letter.pdf). See Quick-commerce on printed page 7 and the opening CEO discussion. Use the active dark stores at exit series.
- Check the quick commerce glossaries in both documents. Each broadly values merchandise at MRP before discounts, uses selling price where MRP is unavailable, includes specified customer charges and taxes, and excludes tips. GOV differs from accounting revenue and customer spend after discounts. Each firm defines its own adjusted EBITDA. The ratio per order spreads segment costs across all orders and cannot measure the incremental profit on one more delivery.

The panel excludes Zepto and other competitors. It cannot support a national market share claim. End-of-period store counts give footprint, with no adjustment for opening dates or floor area.

## Rebuild in Excel

Skills to practice include financial disclosure extraction, consistent denominators, absolute versus relative changes, and a two-factor variance bridge.

1. Download the letters and find the two tables for each firm. Begin a blank worksheet with the same A:H headers as data.csv. Enter older quarters first. Keep GOV and adjusted EBITDA in ₹ crore, orders in millions and average order value (AOV) in rupees. Type the reported percentages as numbers, e.g. −0.9 for −0.9%. Compare your entries against the supplied extract.
2. Add I for the discrepancy in crore, `=C2-D2*E2/10`. Since ten million rupees is one crore, 141.7 million orders × ₹665 implies ₹9,423.05 crore. The disclosed Blinkit value is ₹2.05 crore lower. Retain that discrepancy. Published counts and basket sizes have limited precision.
3. In J calculate margin points with `=100*G2/C2`. K gives rupees per order with `=10*G2/D2`. Copy I:K through row 11. Flag `=OR(ABS(I2/C2)>=0.002,ABS(J2-H2)>=0.1)`. These review tolerances of 0.2% relative GOV and 0.1 percentage point of margin account for rounding. Investigate flags against the letter before changing any value.
4. Leave L:R blank on rows 2 and 7, since the first quarter of each company has no predecessor. In row 3 calculate sequential growth in percent with L `=100*(C3/C2-1)` and M `=100*(F3/F2-1)`. N is net additions `=F3-F2`. Use number format here because the formulas already multiply by 100.
5. In O use `=(D3-D2)*E2/10` to value additional orders at the previous average basket. P uses `=D3*(E3-E2)/10` to capture the basket change across current orders. This convention puts the interaction into the basket term. A change in category mix can move AOV even when individual prices stay fixed.
6. Q is `=C3-C2-O3-P3`. Verify that it equals `=I3-I2` within rounding. R is `=100*(J3-J2)` in basis points, where one point of percentage margin equals 100 basis points. Copy L3:R3 to rows 4–6 and 8–11 using relative references. Check the net additions against the two management commentaries.
7. Build a waterfall for each firm with Q3 GOV, O, P, Q and Q4 GOV. Set both endpoints as totals. Plot K separately across quarters with a shared zero line. Look for a period in which growth and the loss per order improved together before interpreting the final quarter.
8. Run `python run.py` in this directory with Python 3.9 or newer to reproduce [results.csv](results.csv). The script checks row counts, quarter order, input signs for scale measures, both tolerances and each bridge. Its columns after firm and quarter correspond to I:R.

## Interview practice

**How would you summarize it?** “I looked at how two delivery networks grew in the same quarter. Blinkit's extra orders would have added about ₹2,220 crore at the old basket size, but smaller baskets offset ₹595 crore. Instamart grew almost as fast in percentage terms while its adjusted loss per order reached nearly ₹95. I would ask for mature-store performance before calling that a structural disadvantage.”

**Why avoid GOV per closing store?** A location opened in late March adds one full store to the denominator and contributes only a few days of orders. Dividing quarterly sales by the closing count can penalize the faster rollout. Active store-days would make a better denominator.

**Learning check.** Explain why similar growth percentages can conceal different rupee gains. Rebuild the bridge in reverse order using earlier order counts for the basket effect and the new basket for the volume effect. The attribution will change, but the total must tie back to the same disclosed GOV movement.

## Independent practice

**Skills to build** — Quarterly disclosures, unit conversion and volume versus basket analysis.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Hold the previous quarter’s basket value fixed and isolate the rupee contribution of order growth.

**Learning check.** How can similar growth rates conceal very different losses? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
