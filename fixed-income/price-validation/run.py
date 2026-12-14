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

    quotes = [r for r in read('quotes') if r['Bond']==name]
    if len(quotes)!=1:
        rows.append([name,value,'','','','Missing or duplicate quote'])
        continue
    q = quotes[0]
    mark = float(q['Dealer'])
    age = (date(2025,4,30)-date.fromisoformat(q['QuoteDate'])).days
    gap = mark-value
    issues = []
    if age<0 or age>2: issues.append('Review date')
    if abs(gap)>.5: issues.append('Review price')
    rows.append([name,value,mark,gap,age,' / '.join(issues) or 'Pass'])
save(['Bond','Independent price','Dealer mark','Gap per 100','Age days','Decision'],rows)
