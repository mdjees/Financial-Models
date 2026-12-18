"""Choose a monthly order for a hypothetical Swift accessory programme."""
from pathlib import Path
from statistics import mean
from math import ceil
import csv

folder = Path(__file__).resolve().parent
with (folder / 'data.csv').open() as f:
    months, counts = zip(*list(csv.reader(f))[1:])
assert list(months) == [f'{y}-{m:02}' for y in (2024, 2025) for m in range(1, 13)]
units = list(map(int, counts))
assert min(units) > 0 and sum(units[:12]) == 172808 and sum(units[12:]) == 189262

# Assume one time-limited promotion kit for each car dispatched.
# Any missing kit is rushed in. Excess kits expire each month.
train, test = units[:12], units[12:]
excess_cost = 50

def evaluate(order, actuals, rush_cost):
    excess = sum(max(order-x, 0) for x in actuals)
    rushed = sum(max(x-order, 0) for x in actuals)
    assert excess-rushed == order * len(actuals) - sum(actuals)
    return excess, rushed, excess_cost*excess + rush_cost*rushed

with (folder / 'results.csv').open('w', newline='') as out, (folder / 'monthly.csv').open('w', newline='') as detail:
    report, audit = csv.writer(out), csv.writer(detail)
    report.writerow(['rush_inr','excess_inr','policy','monthly_kits','2024_cost_inr','2025_expired','2025_rushed','2025_cost_inr','2025_saving_vs_mean_inr'])
    audit.writerow(['month','policy','kits','dispatches','expired','rushed','cost_inr'])
    for rush in [50,100,150,250]:
        baseline = round(mean(train))
        rank = ceil(len(train)*rush/(rush+excess_cost))
        order = sorted(train)[rank-1]
        # Cost is piecewise linear. Check all possible breakpoints.
        assert evaluate(order,train,rush)[2] == min(evaluate(q,train,rush)[2] for q in train)
        reference = evaluate(baseline,test,rush)[2]
        for name, q in [('mean',baseline),('quantile',order)]:
            excess, rushed, cost = evaluate(q,test,rush)
            report.writerow([rush,excess_cost,name,q,evaluate(q,train,rush)[2],excess,rushed,cost,reference-cost])
            if rush == 150:
                for month,x in zip(months[12:],test):
                    audit.writerow([month,name,q,x,*evaluate(q,[x],rush)])
print((folder / 'results.csv').read_text())
