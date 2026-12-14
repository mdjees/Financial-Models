from pathlib import Path
import csv, math, statistics, sqlite3
from datetime import date
base = Path(__file__).resolve().parent
def read(name):
    with (base / (name + '.csv')).open(newline='', encoding='utf-8-sig') as file:
        return list(csv.DictReader(file))
def save(header, rows):
    with (base / 'results.csv').open('w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)

def price(face, coupon, years, yield_rate):
    if years < 1 or yield_rate <= -1:
        raise ValueError('Use positive whole years and an annual yield above -100%.')
    return sum(face*coupon/(1+yield_rate)**t for t in range(1,years+1)) + face/(1+yield_rate)**years

rows = []
for bond in read('holdings'):
    name = bond['Bond']
    face, coupon, rate = [float(bond[key]) for key in ('Face','Coupon','Yield')]
    years, units = int(bond['Years']), int(bond['Units'])
    value = price(face,coupon,years,rate)
    up = price(face,coupon,years,rate+.0001)
    down = price(face,coupon,years,rate-.0001)
    dv01 = (down-up)/2

    rows.append([name,units,value,units*value,units*dv01,units*(price(face,coupon,years,rate+.01)-value)])
total = sum(r[3] for r in rows)
for r in rows:
    r.extend([r[3]/total,r[4]/(total*.0001)])
save(['Bond','Units','Price','Position value','Position DV01','PnL plus 100bp','Weight','Duration contribution'],rows)
print('Portfolio modified duration:',sum(r[-1] for r in rows))
