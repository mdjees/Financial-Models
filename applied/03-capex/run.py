"""Run with Python 3.9+. Inputs and outputs live beside the script."""
from pathlib import Path
import csv

folder = Path(__file__).resolve().parent

def read(name):
    with (folder / name).open() as f:
        return list(csv.DictReader(f))

def save(name, rows):
    with (folder / name).open('w', newline='') as f:
        writer = csv.writer(f)
        for row in rows:
            writer.writerow([round(v, 8) if isinstance(v, float) else v for v in row])

def solve(fn):
    # Both equations fall as the rate increases. Retain the half containing zero.
    lo, hi = 0, 1
    assert fn(lo) >= 0 >= fn(hi), 'No root between 0% and 100%'
    for _ in range(70):
        mid = (lo + hi) / 2
        if fn(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def pv(values, rate):
    return sum(v / (1 + rate)**t for t, v in enumerate(values, 1))

data = {r['metric']: float(r['value']) for r in read('data.csv')}
cost, tariff = data['Cost'], data['Tariff']
first, total = data['Year one generation'], data['Lifetime generation']
years = range(1, int(data['Contract']) + 1)
assert abs(first * tariff / 10 - data['Indicative annual revenue']) < .5
assert 0 < first * 1000 / (data['Capacity'] * 8760) < 1
decay = solve(lambda d: sum(first*(1-d)**(t-1) for t in years) - total)
print('Implied annual decline', format(decay,'.5%'))
flows = [['case','year','million_kwh','gross_cr','expense_cr','pre_tax_flow_cr','cumulative_cr']]
summary = [['case','hurdle','annual_decline','npv_cr','irr','break_even_inr_kwh','payback_year_end']]
for s in read('scenarios.csv'):
    label = s['case']
    share, growth, multiplier = (float(s[k]) for k in list(s)[1:])
    units = [first*multiplier*(1-decay)**(t-1) for t in years]
    assert abs(sum(units) - total * multiplier) < 1e-6
    expense = [cost*share*(1+growth)**(t-1) for t in years]
    cash = [u*tariff/10 - e for u,e in zip(units,expense)]
    assert min(cash) > 0
    flows.append([label,0,0,0,0,-cost,-cost])
    balance, payback = -cost, None
    for t,u,e,c in zip(years,units,expense,cash):
        balance += c
        flows.append([label,t,u,c+e,e,c,balance])
        if balance >= 0 and payback is None:
            payback = t
    irr = solve(lambda r: pv(cash,r) - cost)
    assert abs(pv(cash,irr)-cost) < 1e-6
    for hurdle in (.06,.08,.10):
        threshold = 10*(cost+pv(expense,hurdle))/pv(units,hurdle)
        npv = pv(cash,hurdle) - cost
        assert abs(npv - (tariff-threshold)*pv(units,hurdle)/10) < 1e-6
        summary.append([label,hurdle,decay,npv,irr,threshold,payback])
save('flows.csv', flows)
save('results.csv', summary)
