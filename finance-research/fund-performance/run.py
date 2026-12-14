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

from calendar import monthrange
rows = []
reference_dates = None
for position in read('positions'):
    fund = position['Fund']
    history = sorted((r for r in read('nav') if r['Fund']==fund),key=lambda r:r['MonthEnd'])
    dates = [date.fromisoformat(r['MonthEnd']) for r in history]
    months = [d.year * 12 + d.month for d in dates]
    if len(dates) < 3 or any(d.day != monthrange(d.year,d.month)[1] for d in dates) or any(b-a != 1 for a,b in zip(months, months[1:])):
        raise ValueError(f'{fund}: use consecutive, unique month ends (at least three).')
    if reference_dates is not None and dates != reference_dates:
        raise ValueError(f'{fund}: fund date ranges must agree.')
    reference_dates = dates
    if any(not math.isfinite(float(r[k])) or float(r[k]) <= 0 for r in history for k in ('NAV','Benchmark')):
        raise ValueError(f'{fund}: NAVs and benchmarks must be finite and positive.')
    prices = [float(r['NAV']) for r in history]
    monthly = [b/a-1 for a,b in zip(prices,prices[1:])]
    total_return = prices[-1]/prices[0]-1
    benchmark = float(history[-1]['Benchmark'])/float(history[0]['Benchmark'])-1
    drawdown = min(v/max(prices[:i+1])-1 for i,v in enumerate(prices))
    rows.append([fund,total_return,benchmark,total_return-benchmark,statistics.stdev(monthly)*math.sqrt(12),drawdown,prices[-1]*float(position['Units']),float(position['Target'])])
total = sum(r[6] for r in rows)
for row in rows:
    weight = row[6]/total
    row.extend([weight,weight-row[7]])
save(['Fund','Period return','Benchmark return','Excess return','Annual volatility','Max drawdown','Value INR','Target','Weight','Drift'],rows)
