# Credit watchlist | Debt service distress

**26 of 47 simulated difficulties were caught by reviewing the highest-scoring fifth of firms each year.** This leaves 21 missed cases and 46 false positives. A credit team would need a second control outside the watchlist.

The binary outcome is inability to service debt within twelve months. Formal bankruptcy is a separate legal event outside the model. Interest coverage, net debt to assets, operating cash flow to assets and the current ratio feed the score. The simulation deliberately makes weaker balance sheets more vulnerable.

## Validation design

Run `python run.py` with Python 3.10+ and no external packages. The seeded generator builds 120 fictional firms over ten annual observations each. A ridge-penalized logistic regression fits 720 rows from 2015–2020. The 2021 gap allows labels to mature. Model weights and training-only scaling parameters are in [weights.csv](weights.csv). The same firms are followed through 2022–24, so this tests later periods only.

Read [results.csv](results.csv) by observation year. Each year selects 24 names before reviewing outcomes. Precision divides caught events by 24. Recall divides them by all events in that year. Brier scores average squared probability errors across all firms. Lower scores beat the training event-rate benchmark when below constant_brier.

All values and labels come from assumptions in scenario(). Performance measures recovery of those assumptions. For an external test, use dated filings available at each decision date, include delisted firms, and freeze the threshold before collecting independent labels.
