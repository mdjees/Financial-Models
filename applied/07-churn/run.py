"""One-quarter-ahead churn baselines. Input units are percentage points."""
import csv
from decimal import Decimal
from statistics import mean
from pathlib import Path

base = Path(__file__).resolve().parent
with (base / 'data.csv').open() as f:
    pairs = list(csv.reader(f))[1:]
periods = [p for p, _ in pairs]
assert periods == [f'{year}Q{q}' for year in range(2023, 2026) for q in range(1,5)]
rates = [Decimal(v)*100 for _,v in pairs]
assert all(0 < x < 10000 and x == int(x) for x in rates)
assert rates[4:8] == [86,80,86,92]  # overlapping 2024 figures in both factbooks
rows = []
for i in range(4, len(rates)):
    actual, recent, seasonal = rates[i], rates[i-1], rates[i-4]
    rows.append([periods[i], actual, recent, seasonal, actual-recent, actual-seasonal,
                 abs(actual-recent), abs(actual-seasonal)])
with (base / 'results.csv').open('w', newline='') as f:
    out = csv.writer(f)
    out.writerow(['period','actual_bp','lag1_bp','lag4_bp','error1_bp','error4_bp',
                  'abs_error1_bp','abs_error4_bp'])
    out.writerows(rows)
print((base / 'results.csv').read_text())
for label, sample in [('2024', rows[:4]), ('2025', rows[4:]), ('Both', rows)]:
    print(label, 'mean absolute error in basis points, lag 1 and lag 4:',
          *[mean(r[k] for r in sample) for k in (6,7)])
