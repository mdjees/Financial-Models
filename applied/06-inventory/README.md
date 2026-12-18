# How many promotional kits should go to print?

**Inventory planning · India · Intermediate**  
A campaign manager can save money by printing more kits, even if thousands end up in the recycling bin. The tricky question is whether the emergency printing bill really justifies that waste.

## The decision

Suppose a supplier puts a dated promotional kit into every Maruti Suzuki Swift dispatched to an Indian dealer. It commits to a fixed monthly print quantity in advance. Unused material expires at month end, and a backup printer can cover every shortage. An expired kit costs ₹50 and rushing a missing kit adds ₹150 over the normal cost. Routine cost for fulfilled orders is common to both plans and cancels in the comparison.

**Only the vehicle counts are observed.** The campaign, one-to-one kit requirement, capacity and costs are assumptions. These records measure wholesale dispatches, so they cannot establish customer demand, dealer stock or actual savings.

| Monthly print plan from 2024 | Kits per month | 2025 expired | 2025 rushed | 2025 mismatch cost |
|---|---:|---:|---:|---:|
| Rounded average | 14,401 | 3,619 | 20,069 | ₹31,91,300 |
| Cost-based order | 16,422 | 15,441 | 7,639 | ₹19,17,900 |

The second plan saves a modeled **₹12,73,400 (39.9%)**. It avoids 12,430 emergency kits while wasting 11,822 more. That second number matters to procurement. I would first ask the printer to quote a reusable insert plus a small dated sticker. If that makes leftovers reusable, this single-month model needs to change.

## Trace the evidence

- [Drive With Saran, Swift monthly dispatch table](https://drivewithsaran.com/model/maruti-suzuki-swift) supplies the 24 monthly counts in [data.csv](data.csv). The extract covers January 2024 through December 2025, sorted oldest first. Commas were removed from counts and dates converted to YYYY-MM.
- [CarBikeGPT, Swift monthly history](https://www.carbikegpt.com/cars/maruti-suzuki/swift/monthly-sales) agrees on the 2024 total of 172,808 and all six January–June 2025 figures totaling 93,098. The second table has gaps. The full 2025 total of 189,262 is the sum of the first source's 12 rows. Both are secondary compilations.
- [V3Cars, April 2024](https://www.v3cars.com/news/april-2024-cars-sales-analysis-hatchback-yoy-mom-change-6-month-trend) also reports the unusually low 4,094. Keep it. Removing a real low month would flatter the case for extra inventory.

## Rebuild it from a blank sheet

Practice sorting, percentiles, conditional formulas, weighted costs, sensitivity analysis and testing on a later period. Basic spreadsheets are enough.

1. Copy the two source columns into A and B, headers in row 1. Check that each month appears once. Sum B2:B13 and B14:B25 separately against the totals above. Set the 2025 rows aside until you have chosen the plans.
2. Put 50 in H2 for waste and 150 in H3 for the rush premium. In H4 enter `=H3/(H2+H3)`. You should get 75%. When short supply costs three times as much as excess supply, it pays to cover the higher part of the demand distribution.
3. Calculate the baseline in H5 with `=ROUND(AVERAGE(B2:B13),0)`. In H6 enter `=SMALL(B2:B13,ROUNDUP(COUNT(B2:B13)*H4,0))`. This selects the ninth lowest month, 16,422. A spreadsheet percentile function may interpolate. Here the goal is to pick the first observed quantity covering at least 75% of months. Any quantity through the tenth value ties on 2024 cost at this exact fraction. Pick the smaller endpoint to limit waste.
4. In C14 compute unused kits with `=MAX($H$6-B14,0)`. In D14 compute emergency kits with `=MAX(B14-$H$6,0)`. In E14 enter `=C14*$H$2+D14*$H$3`. Copy down through row 25. January 2025 has 17,081 dispatches, so 659 kits must be rushed at a premium of ₹98,850.
5. Repeat on a copy with H5 as the order. Compare annual costs using the same dates. Divide the difference by the baseline bill. Check that annual expired minus rushed equals 12 times planned quantity minus total dispatches. Reconcile the two plans against [monthly.csv](monthly.csv).
6. Try rush premiums of ₹50, ₹100 and ₹250. Recalculate the order each time. At ₹50 the preferred quantity falls to 15,370 and savings shrink to ₹1,16,000. Review all eight rows in [results.csv](results.csv). For a useful chart, place rush premium along the bottom and plot each plan's annual cost as a separate line.
7. For the code version, keep the CSV and [run.py](run.py) together. Open a terminal there and run `python run.py` with Python 3. No packages are needed. The script also tests the training cost at every observed order quantity.

## Interview practice

> I compared two purchasing rules using actual monthly dispatches as the driver for a hypothetical print order. I fixed both rules using 2024 and scored them on 2025. With emergency printing three times as expensive as waste, the cost-based plan cut the simulated bill by about 40%. I would verify the printer's premium and capacity before proposing that order because the plan also throws away more kits.

**Why might the result fail next year?** The 2025 dispatch total exceeded 2024 by about 9.5%. A high order benefited from growth as well as the assumed rush cost. With only one year for calibration I cannot separate those effects reliably. I would test several rolling years and compare a growth-adjusted forecast.

**What did this teach me?** The best order depends on the consequences of an error. A high order can win on cost and lose on waste. A good recommendation has to show both.

## Independent practice

**Skills to build** — Quantiles, asymmetric costs and out-of-sample testing.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Make the two costs equal and check which policy wins. Compare the number of expired kits.

**Learning check.** When is it worth accepting more waste? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
