# Subscription cohorts | Six-month acquisition economics

**The seven mature 2025 cohorts all missed six-month payback.** A retention model from earlier cohorts projected ₹952.18 per subscriber against ₹850 acquisition cost. Actual contribution ranged from ₹736 to ₹840. Review the retention change before increasing spend.

Run `python run.py` with standard Python 3.10+. The synthetic simulation starts 150 subscribers each month. Each active month earns ₹220 after variable expenses. Six-month LTV sums those contributions per original subscriber before acquisition costs. Payback is the first month cumulative contribution covers acquisition. No terminal value, discounting or fixed overhead is assumed.

The January–April 2024 cohorts provide complete training histories before the January 2025 test begins. The forecast uses pooled surviving subscriber-months divided by preceding at-risk subscriber-months to estimate constant renewal. The simulation lowers retention in 2025 while acquisition costs rise. As of December 2025 only seven cohorts from that year have matured. [Results](results.csv) leave incomplete outcomes blank. Comparing equal ages prevents immature accounts from artificially depressing measured LTV.
