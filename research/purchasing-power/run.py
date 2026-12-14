import csv
from pathlib import Path

base = Path(__file__).resolve().parent
with (base/'inputs.csv').open(encoding='utf-8') as source:
    data = list(csv.reader(source))[1:]

header = 'category,inflation_pct,cost_now_inr,real_value_inr,loss_inr'
rows = []
for category, old, new in data:
    ratio = float(new)/float(old)
    real = 100/ratio
    assert abs(real * ratio - 100) < 1e-8
    rows.append([category,100*(ratio-1),100*ratio,real,100-real])
rows.sort(key=lambda item: item[-1], reverse=True)

with (base/'results.csv').open('w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(header.split(','))
    for record in rows:
        assert len(record) == len(header.split(','))
        writer.writerow([round(v, 4) if isinstance(v, float) else v for v in record])
