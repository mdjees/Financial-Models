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

t = read('terms')[0]
principal, coupon, discount, hazard, recovery = [float(t[k]) for k in ('principal','coupon','discount','annual_default','recovery')]
years = int(t['years'])
rows = []
for year in range(1, years + 1):
    opening = (1-hazard)**(year-1)
    surviving = opening*(1-hazard)
    coupon_cash = surviving*principal*coupon
    principal_cash = surviving*principal if year == years else 0
    recovery_cash = opening*hazard*principal*recovery
    present_value = (coupon_cash+principal_cash+recovery_cash)/(1+discount)**year
    rows.append([year,opening,surviving,coupon_cash,principal_cash,recovery_cash,present_value])
save(['Year','Opening survival','Closing survival','Coupon cash','Principal cash','Recovery cash','PV'],rows)
print('Loan value in lakh:', round(sum(row[-1] for row in rows),2))
