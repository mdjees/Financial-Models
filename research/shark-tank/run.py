import csv
from pathlib import Path

base = Path(__file__).resolve().parent
with (base/'inputs.csv').open(encoding='utf-8') as source:
    data = list(csv.reader(source))[1:]

from statistics import median
header = 'pitch,company,ask_post_money_lakh,offer_post_money_lakh,discount_pct,extra_dilution_pp,total_funding_lakh'
rows, discounts = [], []
for pitch,name,ask,stake,cash,pct,debt in data:
    ask_price = 100*float(ask)/float(stake)
    if not cash:
        rows.append([pitch,name,ask_price,'','','',''])
        continue
    assert 0 < float(pct) <= 100
    agreed = 100*float(cash)/float(pct)
    gap = 100*(1-agreed/ask_price)
    rows.append([pitch,name,ask_price,agreed,gap,float(pct)-float(stake),float(cash)+float(debt)])
    if not float(debt):
        discounts.append(gap)
print('Equity-only median discount (%)',round(median(discounts),2))

with (base/'results.csv').open('w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(header.split(','))
    for record in rows:
        assert len(record) == len(header.split(','))
        writer.writerow([round(v, 4) if isinstance(v, float) else v for v in record])
