# Workforce reductions | Company-level scenario

**The review list captured 28 of 58 synthetic announcements.** Precision fell from 50% to 29% between the first and last test years. In the final year the Brier improvement over a constant forecast was only 0.0026.

The outcome is a company-wide workforce reduction announcement within twelve months. The simulation links announcements to revenue per employee growth, margin change, payroll intensity and cash runway. A strategy shift or merger could drive actual decisions independently of those inputs. This demonstration cannot support predictions about real employers or individuals.

## Validation design

Run `python run.py` with Python 3.10+ and no external packages. The seeded generator builds 120 fictional firms over ten annual observations each. A ridge-penalized logistic regression fits 720 rows from 2015–2020. The 2021 gap allows labels to mature. Model weights and training-only scaling parameters are in [weights.csv](weights.csv). The same firms are followed through 2022–24, so this tests later periods only.

Read [results.csv](results.csv) by observation year. Each year selects 24 names before reviewing outcomes. Precision divides caught events by 24. Recall divides them by all events in that year. Brier scores average squared probability errors across all firms. Lower scores beat the training event-rate benchmark when below constant_brier.

All values and labels come from assumptions in scenario(). Performance measures recovery of those assumptions. For an external test, use dated filings available at each decision date, include delisted firms, and freeze the threshold before collecting independent labels.
