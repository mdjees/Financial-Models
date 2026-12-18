# How much room is there in a ₹2.98 solar tariff?

**Capital budgeting · Gujrai, Uttar Pradesh · 50 MW · Commissioning case, February 2024**

At an 8% hurdle, the illustrative model leaves about **2.7 paise per kWh** between the contracted price and the price needed to recover capital and modeled costs. That is a thin cushion. Before approving a similar bid, I would ask for the operating contract, inverter replacement schedule and a downside generation assessment. This is a reconstruction using public projections for a commissioned plant. It does not establish the operator's actual return.

| At 8% | NPV, ₹ crore | IRR | Break-even ₹/kWh | First year-end with nominal recovery |
|---|---:|---:|---:|---:|
| No expenses, projected volume | 41.95 | 9.76% | 2.593 | 10 |
| Illustrative | 2.93 | 8.13% | 2.953 | 11 |
| Stress | −54.70 | 5.39% | 3.541 | 13 |

The stress case recovers its outlay in nominal terms. Discounting the later receipts changes that conclusion. At 10%, even the zero-expense case falls ₹5.04 crore short on the modeled volume path.

## What to open

Start with [data.csv](data.csv), a hand-transcribed extract of the [Ministry of Power commissioning release, 23 February 2024](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2008360&lang=2&reg=3), paragraphs 2 and 4 of the main text. [SJVN's plant page](https://sjvn.nic.in/en/gujrai-spp-50-mw) corroborates 50 MW and the ₹2.98 tariff with UPPCL. The accounts differ on award timing, which is excluded. The generation figures are expectations at commissioning. The ₹32 crore figure provides a rough check only.

[scenarios.csv](scenarios.csv) contains analyst choices. The illustrative first-year operating expense is 1% of cost, escalating 3% each year. Stress uses 1.5%, growing 4%, and cuts every year's output by 10%. The 6%, 8% and 10% discount rates test sensitivity. None of these scenario parameters is company guidance or an estimate of SJVN's cost of capital.

Run `python run.py` in this directory with Python 3.9 or later. No packages or internet needed. It rebuilds [flows.csv](flows.csv) and [results.csv](results.csv). Rates there are decimals. The script checks physical feasibility, gross revenue, lifetime output, the IRR root and an independent NPV reconciliation through the break-even price.

## Rebuild in Excel

Practice absolute references, geometric series, Goal Seek and discounted cash flow. Use one worksheet per scenario and preserve a blank master.

1. Import data.csv at A1. B2 through B8 should read 281, 2.98, 107, 2477, 25, 50 and 32. In B9 enter a starting annual decline of 0.6%. Set B10 to 8%. Put first-year expense share, escalation and output multiplier in B11 to B13. Start with 1%, 3% and 1.
2. Check units. A million kWh times rupees gives a million rupees. Divide by ten for crore. Thus `=B4*B3/10` gives ₹31.886 crore, consistent with the approximate ₹32 crore headline. First-year capacity factor is `=B4*1000/(B7*8760)`, about 24.4% on a standard 365-day year.
3. Label A15:H15 Year, Baseline million kWh, Scenario million kWh, Revenue, Expense, Flow, Running total and Discounted flow. In row 16 put 0 in A:E and `=-$B$2` in F. Set G16 and H16 equal to F16. This places all construction spending at time zero.
4. In row 17 use A `=A16+1`, B `=$B$4*(1-$B$9)^(A17-1)`, C `=B17*$B$13`, D `=C17*$B$3/10`, E `=$B$2*$B$11*(1+$B$12)^(A17-1)`, F `=D17-E17`, G `=G16+F17` and H `=F17/(1+$B$10)^A17`. Fill through row 41 for 25 operating years.
5. Set B42 to `=SUM(B17:B41)-B5`. In Data → What-If Analysis → Goal Seek set B42 to 0 by changing B9. Expect 0.64789% annual decline. Many production paths fit these two disclosures. A smooth decline is a transparent interpolation, not measured panel performance. Calibrate before applying the downside multiplier.
6. Calculate `=NPV(B10,F17:F41)+F16` and reconcile it to `=SUM(H16:H41)`. Excel discounts the first NPV entry by one period, so keep the initial investment outside. Use `=IRR(F16:F41)` for the discount rate that makes NPV zero. Find the first nonnegative G entry for undiscounted year-end payback.
7. Use `=10*(B2+NPV(B10,E17:E41))/NPV(B10,C17:C41)` for the break-even tariff. Divide lifetime discounted spending by discounted output with the crore conversion reversed. On a copy, replace B3 with the calculated value and confirm NPV is near zero.
8. Duplicate for the other expense and volume assumptions. Recalculate each sheet at 6%, 8% and 10%. Check all nine rows against results.csv. For a more diagnostic test, first reduce only volume and then raise expenses. The combined stress alone cannot tell you which driver matters more.

## Interview practice

**How would you present it?** “I started with the ₹32 crore headline and asked how much would actually be left after capital recovery. I checked the tariff against first-year generation and fitted a production path to the lifetime total. At 8%, my illustrative case just clears the hurdle. The number I would take to a bid meeting is the 2.7 paise cushion, because a small revision to cost or output could consume it.”

**What would you change with internal data?** Replace the single upfront cost with dated draws and use XNPV. Add taxes, working capital, payment delays, outages, major replacements and any residual value. Build debt service and equity cash flows separately. Here cash is pre-tax, unlevered, at year-end with constant tariff, full collection and no terminal proceeds.

**Learning check.** Explain why the ₹32 crore headline cannot simply be repeated 25 times, why IRR stays fixed when the hurdle moves, and why positive payback alone does not settle the decision. Practice the explanation after rebuilding the sheet.

## Independent practice

**Skills to build** — Discounted cash flow, IRR and break-even pricing.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Set operating expenses to zero and test a 10% hurdle. Explain why the project can still fall short.

**Learning check.** Why can nominal payback be misleading? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
