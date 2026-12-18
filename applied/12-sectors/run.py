"""Python 3.10+. Inputs are in percentage units, e.g. 6.5 for 6.5%."""
import csv
from pathlib import Path
from statistics import mean, median
base = Path(__file__).resolve().parent
with (base / 'data.csv').open() as f:
    data = list(csv.DictReader(f))
assert [int(r['year']) for r in data] == list(range(2012, 2026))
sectors = ['bank', 'it', 'pharma', 'fmcg', 'auto']
assert all(data[0][s] == '' for s in sectors)
annual = []
for prev, curr in zip(data, data[1:]):
    bp = round(100 * (float(curr['repo_dec']) - float(prev['repo_dec'])))
    state = 'up' if bp > 0 else 'down' if bp < 0 else 'flat'
    returns = [float(curr[s]) for s in sectors]
    assert min(returns) > -100
    peer = mean(returns)
    spreads = [round(v-peer, 4) for v in returns]
    assert abs(sum(spreads)) < 1e-8
    annual.append([int(curr['year']), bp, state, round(peer, 4), *spreads])
assert sum(r[1] for r in annual) == -275

def output(file, header, rows):
    with (base / file).open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)

output('annual.csv', ['year','change_bp','state','peer_pct']+[s+'_spread_pp' for s in sectors], annual)
summary = []
for delay in (0, 1):
    for state in ('down', 'flat', 'up'):
        sample = [annual[i+delay] for i in range(len(annual)-delay) if annual[i][2] == state]
        for j, sector in enumerate(sectors, 4):
            x = [row[j] for row in sample]
            # Recalculate the mean after dropping each year in turn.
            loo = [mean(x[:k]+x[k+1:]) for k in range(len(x))]
            summary.append(['same' if delay == 0 else 'next', state, sector,
                            len(x), sum(v>0 for v in x),
                            *[round(v, 3) for v in (mean(x), median(x), min(loo), max(loo))]])
output('results.csv', ['return_year','repo','sector','n','above_peer','mean_pp','median_pp','omit_one_min_pp','omit_one_max_pp'], summary)
print((base / 'results.csv').read_text())
