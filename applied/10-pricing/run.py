"""Compare alternative explanations for ice cream consumption."""
from pathlib import Path
import csv
import numpy as np

folder = Path(__file__).resolve().parent
period, q, p, income, temp = np.loadtxt(folder/'data.csv', delimiter=',', skiprows=1).T
assert np.array_equal(period,np.arange(1,31))
assert min(q)>0 and min(income)>0 and (min(p),max(p)) == (0.260,0.292)
assert np.isfinite([q,p,income,temp]).all()
assert q[0]==0.386 and q[-1]==0.548 and temp[17]==72
y = np.log(q)
constant = np.ones(len(y))
models = {'price only':[np.log(p)],'income and weather':[np.log(income),temp],
          'all three':[np.log(p),np.log(income),temp]}
cut = 24
def fit(x, target):
    b, _, rank, _ = np.linalg.lstsq(x,target,rcond=None)
    assert rank == x.shape[1]
    assert abs(sum(target-x@b)) < 1e-8
    return b

predictions = []
with (folder/'results.csv').open('w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['model','intercept','price_elasticity','income_elasticity','temp_slope','training_price_elasticity','holdout_mae_pints','full_sample_r2_log','volume_pct_for_2pct_price_rise','revenue_pct_for_2pct_price_rise'])
    for name, features in models.items():
        x = np.column_stack([constant,*features])
        early = fit(x[:cut],y[:cut])
        predicted = np.exp(x[cut:]@early)
        predictions.append(predicted)
        mae = np.mean(abs(predicted-q[cut:]))
        b = fit(x,y)
        r2 = 1-sum((y-x@b)**2)/sum((y-y.mean())**2)
        has_price = name != 'income and weather'
        impacts = [100*(1.02**k-1) for k in (b[1],b[1]+1)] if has_price else ['','']
        row = [name,b[0],b[1] if has_price else '',*(b[-2:] if name!='price only' else ['','']),
               early[1] if has_price else '',mae,r2,*impacts]
        w.writerow([round(v,6) if isinstance(v,float) else v for v in row])
with (folder/'holdout.csv').open('w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['period','actual_pints',*models])
    for i in range(cut,len(y)):
        w.writerow([i+1,q[i],*[round(a[i-cut],6) for a in predictions]])
print((folder/'results.csv').read_text())
