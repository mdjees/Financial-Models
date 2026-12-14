import csv
from pathlib import Path

base = Path(__file__).resolve().parent
with (base/'inputs.csv').open(encoding='utf-8') as source:
    data = list(csv.reader(source))[1:]

header = 'quarter,z_revenue_per_100,s_revenue_per_100,z_ebitda_per_100,s_ebitda_per_100,margin_gap_bp,contribution_gap_bp,residual_gap_bp,swiggy_catchup_crore'
rows = []
for quarter,*values in data:
    zg,zr,zc,ze,sg,sr,sc,se = map(float, values)
    assert zg > zr > ze and sg > sr > se
    z, s = 100*ze/zg, 100*se/sg
    gap, contribution = 100*(z-s), 100*(zc-sc)
    rows.append([quarter,100*zr/zg,100*sr/sg,z,s,gap,contribution,gap-contribution,sg*gap/10000])

with (base/'results.csv').open('w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(header.split(','))
    for record in rows:
        assert len(record) == len(header.split(','))
        writer.writerow([round(v, 4) if isinstance(v, float) else v for v in record])
