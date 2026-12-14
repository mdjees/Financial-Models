"""Consensus and seasonal earnings forecast benchmarks on synthetic quarterly EPS."""
import csv
from pathlib import Path
from statistics import mean
folder = Path(__file__).resolve().parent
with (folder/'inputs.csv').open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 16
with (folder/'results.csv').open('w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['quarter','sample','actual_eps','consensus','seasonal','surprise_eps',
                     'surprise_pct','vs_guidance','consensus_abs_error','seasonal_abs_error'])
    errors = []
    for i in range(4, len(rows)):
        r = rows[i]
        seasonal = float(rows[i-4]['actual'])
        actual, estimate, lo, hi = [float(r[k]) for k in ['actual','estimate','low','high']]
        assert lo <= hi and r['quarter'][-1] == rows[i-4]['quarter'][-1]
        delta = round(actual-estimate, 3)
        pct = round(100 * delta/abs(estimate),2) if estimate else ''
        status = 'above' if actual > hi else 'below' if actual < lo else 'within'
        err = (abs(delta), round(abs(actual-seasonal),3))
        if i >= 12:
            errors.append(err)
        writer.writerow([r['quarter'],'test' if i >= 12 else 'development',actual,
                         estimate,seasonal,delta,pct,status,*err])
print('Mean absolute errors, consensus and seasonal',*[round(mean(v),4) for v in zip(*errors)])
