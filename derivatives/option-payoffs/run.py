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

legs = read('legs')
rows = []
for strategy in dict.fromkeys(r['Strategy'] for r in legs):
    group = [r for r in legs if r['Strategy']==strategy]
    for spot in range(60,141):
        payoff = debit = 0
        for r in group:
            strike, premium, qty = float(r['Strike']), float(r['Premium']), int(r['Quantity'])
            if r['Type'] not in ('C','P'): raise ValueError('Use C or P')
            intrinsic = max(0,spot-strike) if r['Type']=='C' else max(0,strike-spot)
            payoff += qty*intrinsic
            debit += qty*premium
        rows.append([strategy,spot,payoff,debit,payoff-debit])
save(['Strategy','Expiry spot','Payoff','Net premium paid','Profit per unit'],rows)
