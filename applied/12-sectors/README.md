# Did bank stocks lead after RBI rate increases?

**Macro research · India · 2013–2025 · Intermediate**

A year-end sector review can accidentally tell investors to buy last year's winner. To see how easy that is, compare the same bank index against the same five-sector average using two different clocks.

| Nifty Bank relative to the five-sector average | Higher December repo rate | Lower December repo rate | Unchanged |
|---|---:|---:|---:|
| Average spread during the year | +7.27 pp | −1.67 pp | −10.69 pp |
| Average spread in the following year | −5.45 pp | +2.58 pp | +15.21 pp |
| Years above average in the following year | 1 of 4 | 4 of 6 | 2 of 2 |

The repo rate ended higher in 2014, 2018, 2022 and 2023. Banks beat the five-sector average in three of those years. By the time a researcher knew the full year's rate change, those returns were already history.

| Year rates ended higher | Nifty Bank spread that year | Following year | Nifty Bank spread then |
|---|---:|---|---:|
| 2014 | +24.46 pp | 2015 | −9.62 pp |
| 2018 | +3.74 pp | 2019 | +17.30 pp |
| 2022 | +17.88 pp | 2023 | −17.02 pp |
| 2023 | −17.02 pp | 2024 | −12.44 pp |

**Research decision.** Reject a simple rule that banks should lead after a year of rising rates. Removing any one of the four observations leaves the following-year mean between −13.03 and −1.59 points. Four years, two of them consecutive, give very little independent evidence. A negative average also gives insufficient grounds to claim a reliable reversal.

## Where the numbers come from

[Data extract](data.csv) · [Annual spreads](annual.csv) · [All 30 comparisons](results.csv) · [Python](run.py)

- [Reserve Bank of India, Table 40, July 2026](https://www.rbi.org.in/ScriptS/PublicationsView.aspx?id=23865) lists effective dates for monetary policy rates. The input takes the last available repo rate on or before each 31 December. Blank changes in that column leave the prior rate in force. For example 2024's December reserve requirement changes left the repo rate at 6.50%.
- [RupeeCase, sectoral index calendar returns](https://www.rupeecase.com/guides/sectoral-thematic-investing) tabulates NSE daily closing-price returns rounded to one decimal. The extract uses the first five sector rows for complete years, namely Nifty Bank, IT, Pharma, FMCG and Auto. The provider's partial 2026 column is excluded. These are secondary price returns without dividends. The underlying daily history was not independently reconstructed.
- The peer benchmark is the arithmetic mean of those five annual returns, including the sector being compared. It gives each sector a 20% weight each year. The spread therefore measures relative leadership within this group. A broad market index, fees and reinvested dividends would answer a different question. Calculations retain extra decimals to make the arithmetic traceable despite rounded source inputs.

## Rebuild from scratch

Practice date alignment, basis points, benchmark construction, conditional averages, sample size checks and look-ahead bias. Use an empty spreadsheet and a pivot table or run the accompanying Python file.

1. Make columns A to G match [data.csv](data.csv). Start in 2012 with only the December repo rate of 8.00. Leave the five return cells blank. Use 2013 through 2025 for returns. Record a 5.25% repo rate as 5.25.
2. In H3 enter `=ROUND(100*(B3-B2),0)`. In I3 use `=IF(H3>0,"up",IF(H3<0,"down","flat"))`. Fill through row 15. The 13 changes must sum to −275 basis points. The 2022 move from 4.00% to 6.25% contributes +225. These labels reflect net changes and can conceal moves within a year.
3. In J3 use `=AVERAGE(C3:G3)`. In K3 enter `=C3-$J3` and copy across through O, then down. Check each row totals zero across K to O. In 2022 the five returns averaged 3.32%. The bank index gained 21.2%, giving a spread of 17.88 points.
4. Group K to O by column I in a pivot table. Show averages and counts. Check seven down, four up and two flat observations. To count bank wins when rates rose, use `=COUNTIFS(I3:I15,"up",K3:K15,">0")`.
5. In P4 enter `=I3` and fill down to P15. Group the return spreads by P, ignoring blanks. Now 2014's rate decision is paired with 2015 returns. The last available rate change in 2025 has no complete following return year here, leaving 12 pairs.
6. Filter P to up and copy the four K values to a fresh sheet. Calculate the mean, median and four separate means, excluding a different observation each time. Check [results.csv](results.csv) under next, up, bank. Repeat for another sector before drawing a conclusion.
7. Run `python run.py` in this directory using Python 3.10 or newer. It checks the calendar, cumulative rate change and zero-sum spreads before writing both output files. The median and the omission range show how sensitive each average is to individual years.

## Interview practice

**Give the short version.** Rebuild the timing comparison before practising this answer.

> I tested a sector rotation idea by comparing five Nifty sectors over thirteen years. Bank stocks led the group by about seven points in years when the repo rate ended higher. The catch was timing. At the start of those years I couldn't have known the year-end rate. When I shifted returns forward, banks trailed by about five and a half points and led only once in four years. I'd keep the result as a warning about timing and ask for more evidence before acting.

**Why does the median matter?** In years when rates fell, banks beat the peer average in four of seven cases. The median spread was +7.52 points, yet large shortfalls in 2013 and 2020 pulled the mean below zero. Frequency and size answer different questions.

**What would improve this?** Use timestamped RBI announcements, measure rate surprises against expectations available beforehand and compute total returns over fixed windows. Reserve a later period for testing. This would help separate policy surprises from changes already reflected in prices.

**What to take away.** Keep a column for when each input becomes known. It can change the answer more than the choice of statistical model.

## Independent practice

**Skills to build** — Date alignment, benchmarks and leave-one-out testing.

**Run the saved analysis** from this folder after extracting the ZIP. Open a terminal here and enter the following.

```sh
python run.py
```

Compare [the input](data.csv) with [the saved results](results.csv). Start with the units and the first usable row. If your numbers differ, check the time period and rounding before changing a formula.

**Try it yourself.** Shift each return forward one year and explain what happens to the final observation.

**Learning check.** When could an investor actually have known the rate regime? Explain this without looking at the tables, then give one example from the data and one reason your answer might change.
