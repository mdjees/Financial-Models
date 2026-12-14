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

    market = float(next(r['MarketPrice'] for r in read('observed') if r['Bond']==name))
    if market <= 0:
        raise ValueError('Market price must be positive')
    low, high = -.95, 1.
    while price(face,coupon,years,low)<market:
        low = (low-1)/2
        if low <= -1:
            raise ValueError('Price exceeds the supported numerical range.')
    while price(face,coupon,years,high)>market:
        high = 2*high+1
    for step in range(100):
        middle = (low+high)/2
        if price(face,coupon,years,middle)>market:
            low = middle
        else:
            high = middle
    rows.append([name,value,market,(high+low)/2,dv01/value/.0001,(down+up-2*value)/value/.0001**2,dv01])
save(['Bond','Model price','Observed price','Implied YTM','Modified duration','Convexity','DV01 per bond'],rows)
