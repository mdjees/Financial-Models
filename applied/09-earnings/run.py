"""Consolidated numbers in INR crore. Python 3.10+, standard library only."""
from pathlib import Path
import csv
from collections import defaultdict

base = Path(__file__).resolve().parent
firms = defaultdict(dict)
with (base / "data.csv").open() as f:
    for r in csv.DictReader(f):
        years = firms[r["symbol"]]
        year = int(r["march_year"])
        assert year not in years
        years[year] = tuple(int(r[k]) for k in ("net_profit_cr", "operating_cash_cr", "assets_cr"))
assert len(firms) == 5
assert firms["INFY"][2025][:2] == (26750, 35694)  # audited comparatives
summary = []
with (base / "annual.csv").open("w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["symbol", "march_year", "cfo_per_profit", "profit_less_cfo_cr", "avg_assets_cr", "accrual_pct"])
    for company, years in firms.items():
        assert sorted(years) == [2022, 2023, 2024, 2025]
        total_profit = total_cash = shortfalls = 0
        for y in (2023, 2024, 2025):
            profit, cash, assets = years[y]
            avg = (years[y-1][2] + assets) / 2
            assert profit > 0 and avg > 0, "Review loss years and asset balances separately"
            out.writerow([company, y, round(cash/profit, 4), profit-cash, avg,
                          round(100*(profit-cash)/avg, 3)])
            shortfalls += cash < profit
            total_profit += profit
            total_cash += cash
            if y == 2024:
                interim = total_cash / total_profit
        summary.append([company, total_profit, total_cash, round(total_cash/total_profit, 4),
                        shortfalls, round(interim, 4), round(cash/profit, 4)])
with (base / "results.csv").open("w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["symbol","profit_3y_cr","cfo_3y_cr","conversion_3y","years_below_1",
                  "conversion_FY23_24","conversion_FY25"])
    out.writerows(sorted(summary, key=lambda r:r[3]))
print((base / "results.csv").read_text())

# Independent reconciliation using the company's consolidated cash flow statement.
with (base / "infosys.csv").open() as f:
    bridge = [(item, int(a), int(b)) for item, a, b in list(csv.reader(f))[1:]]
for i, year in [(1, 2024), (2, 2025)]:
    assert bridge[0][i] == firms["INFY"][year][0]
    assert sum(r[i] for r in bridge) == firms["INFY"][year][1]
change = sum(b-a for _, a, b in bridge)
with (base / "bridge.csv").open("w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["driver", "change_cr", "share_of_cfo_change_pct"])
    for item, a, b in sorted(bridge, key=lambda r: r[2]-r[1], reverse=True):
        out.writerow([item, b-a, round(100*(b-a)/change, 2)])
    out.writerow(["Total change", change, 100])
