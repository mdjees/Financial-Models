import csv
from pathlib import Path

base = Path(__file__).resolve().parent
with (base/'inputs.csv').open(encoding='utf-8') as source:
    data = list(csv.reader(source))[1:]

header = 'index,prior_close_estimate,change_pct,excess_bp,excess_inr_on_100000,beta_0.8_excess_bp,beta_1.2_excess_bp,breakeven_beta'
rows = []
benchmark = float(dict((name,ret) for name,price,ret in data)['Nifty 50'])
for name, price, ret in data:
    ret = float(ret)
    prior = float(price)/(1+ret/100)
    excess = 100*(ret-benchmark)
    assert abs(prior*(1+ret/100)-float(price)) < 1e-6
    rows.append([name,prior,ret,excess,10*excess,100*(ret-.8*benchmark),100*(ret-1.2*benchmark),ret/benchmark])

with (base/'results.csv').open('w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(header.split(','))
    for record in rows:
        assert len(record) == len(header.split(','))
        writer.writerow([round(v, 4) if isinstance(v, float) else v for v in record])
