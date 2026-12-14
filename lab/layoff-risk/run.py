"""Synthetic company-year panel. All ratios are decimals except multiples."""
from pathlib import Path
from random import Random
from math import exp
from statistics import mean, pstdev
import csv

folder = Path(__file__).resolve().parent
rng = Random(7125)

def logistic(z):
    return 1 / (1 + exp(-z))

features = ['sales_per_employee_growth', 'margin_change', 'payroll_to_sales', 'cash_runway_months']

def scenario(stress):
    productivity = 0.04 - 0.08*stress + rng.gauss(0, 0.09)
    margin = 0.015 - 0.025*stress + rng.gauss(0, 0.045)
    payroll = min(1, max(0.05, 0.36 + 0.05*stress + rng.gauss(0, 0.10)))
    runway = max(1, 15 - 3*stress + rng.gauss(0, 5))
    # Simulated announcement of a company-wide workforce reduction next year.
    odds = -1.9 - 3*productivity - 8*margin + 2.8*(payroll-0.36) - 0.07*(runway-15)
    return [productivity, margin, payroll, runway], logistic(odds)


def panel():
    # Annual observation just after year-end, followed by one binary outcome.
    for company in range(120):
        fragility = rng.gauss(0, 0.55)
        for year in range(2015, 2025):
            cycle = 0.5 if year in (2019, 2022, 2024) else 0
            stress = fragility + cycle + rng.gauss(0, 0.65)
            x, likelihood = scenario(stress)
            yield year, company, x, int(rng.random() < likelihood)

rows = list(panel())
# 2021 is a gap so the latest training outcome is observable before testing.
train = [r for r in rows if r[0] <= 2020]
center, scale = [], []
for k in range(len(features)):
    values = [x[k] for _, _, x, _ in train]
    center.append(mean(values))
    scale.append(pstdev(values))

def design(x):
    return [1] + [(v - m) / s for v, m, s in zip(x, center, scale)]

def predict(z, w):
    return logistic(sum(a*b for a, b in zip(z, w)))

# Full-batch logistic regression, intercept exempt from L2 penalty.
matrix = [(design(x), y) for _, _, x, y in train]
coef = [0.] * (len(features) + 1)
for _ in range(300):
    grad = [0.] * len(coef)
    for z, y in matrix:
        error = predict(z, coef) - y
        for j, value in enumerate(z):
            grad[j] += error * value
    for j, g in enumerate(grad):
        coef[j] -= 0.7 * (g / len(matrix) + (0.005 * coef[j] if j else 0))

prior = mean(y for _, y in matrix)
output = []
for year in range(2022, 2025):
    test = [(predict(design(x), coef), y) for t, _, x, y in rows if t == year]
    assert all(0 <= p <= 1 for p, _ in test)
    top = sorted(test, key=lambda row: -row[0])[:len(test)//5]
    positives = sum(y for _, y in test)
    caught = sum(y for _, y in top)
    output.append([year, len(test), positives, len(top), caught, caught / len(top),
                   caught / positives if positives else '', mean((p-y)**2 for p,y in test),
                   mean((prior-y)**2 for _, y in test)])

def write(name, labels, records):
    with (folder / name).open('w', newline='', encoding='utf8') as f:
        out = csv.writer(f)
        out.writerow(labels)
        for row in records:
            out.writerow([round(a, 5) if isinstance(a, float) else a for a in row])

write('results.csv', ['year','firms','events','reviewed','caught','precision','recall',
                      'brier','constant_brier'], output)
write('weights.csv', ['term','coefficient','train_mean','train_sd'],
      zip(['intercept'] + features, coef, [0]+center, [1]+scale))
assert len(train) == 720 and len(output) == 3
print(*output, sep='\n')
