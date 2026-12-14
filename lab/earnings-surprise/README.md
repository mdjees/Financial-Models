# Earnings surprise | Consensus versus seasonal baseline

**Consensus averaged 0.06 per share of absolute error compared with 0.07 for the prior-year quarter** in the four held-out 2025 quarters. Q3 beat consensus despite recording a loss. Four observations for one fictional issuer are insufficient to infer a reliable forecasting advantage.

Run `python run.py` with standard Python 3.10+. The [synthetic EPS series](inputs.csv) assumes estimates and management guidance frozen before each announcement. Keep dates ordered and quarters consecutive. 2022 establishes the seasonal lag. 2023–24 illustrate scoring.

[Results](results.csv) compare actual EPS with both the prior-year quarter and consensus, plus the company guidance range. Surprise equals actual less consensus. Percentage surprise divides by absolute consensus, left blank at zero. Compare absolute deviations near zero to avoid misleading percentages. Market prices are outside the analysis.
