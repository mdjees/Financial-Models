"""Python 3.10+. Run from anywhere. No packages required."""
import csv
from pathlib import Path
from statistics import correlation, linear_regression

base = Path(__file__).resolve().parent
with (base / 'data.csv').open() as f:
    data = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]
assert [r['fy_end'] for r in data] == list(range(2015, 2026))
companies = ['asian', 'berger', 'kansai']
levels = []
for r in data:
    assert r['crude_inr_bbl'] > 0
    margins = []
    for name in companies:
        assert r[name + '_sales'] > 0
        margin = 100 * r[name + '_op'] / r[name + '_sales']
        assert abs(margin - r[name + '_opm']) < 0.51, (name, r['fy_end'])
        margins.append(margin)
    group = 100 * sum(r[n+'_op'] for n in companies) / sum(r[n+'_sales'] for n in companies)
    assert min(margins) <= group <= max(margins)
    levels.append([int(r['fy_end']), r['crude_inr_bbl'], group, *margins])

def output(file, header, rows):
    with (base / file).open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows([[round(v, 4) if isinstance(v, float) else v for v in row] for row in rows])

changes = []
for prev, curr in zip(levels, levels[1:]):
    oil = 100 * (curr[1] / prev[1] - 1)
    changes.append([curr[0], oil, curr[2], *[x-y for x, y in zip(curr[2:], prev[2:])]])
names = ['group', *companies]
output('annual.csv', ['fy_end','oil_change_pct','group_margin_pct']+[n+'_change_pp' for n in names], changes)
shock = max(changes, key=lambda r: abs(r[1]))[0]
results = []
for i, name in enumerate(names, 3):
    for label, pairs in [
        ('same_year', [(r[1], r[i]) for r in changes]),
        ('omit_FY'+str(shock), [(r[1], r[i]) for r in changes if r[0] != shock]),
        ('prior_oil', [(p[1], c[i]) for p, c in zip(changes, changes[1:])])
    ]:
        x, y = zip(*pairs)
        results.append([name, label, len(x), correlation(x, y), 10 * linear_regression(x, y).slope])
output('results.csv', ['company','test','n','pearson_r','slope_pp_per_10pct_oil'], results)
print((base / 'results.csv').read_text())
