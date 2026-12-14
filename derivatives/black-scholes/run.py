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

def normal(x):
    return (1+math.erf(x/math.sqrt(2)))/2
rows = []
for r in read('options'):
    s,k,t,rate,vol,q = [float(r[key]) for key in ('Spot','Strike','Years','Rate','Volatility','DividendYield')]
    if min(s,k,t,vol)<=0: raise ValueError('Spot, strike, time and volatility must be positive')
    root = math.sqrt(t)
    d1 = (math.log(s/k)+(rate-q+vol**2/2)*t)/(vol*root)
    d2 = d1-vol*root
    ds, dk = math.exp(-q*t), math.exp(-rate*t)
    density = math.exp(-d1*d1/2)/math.sqrt(2*math.pi)
    for kind, sign in [('Call',1),('Put',-1)]:
        n1, n2 = normal(sign*d1), normal(sign*d2)
        price = sign*(s*ds*n1-k*dk*n2)
        delta = sign*ds*n1
        gamma = ds*density/(s*vol*root)
        theta = (-s*ds*density*vol/(2*root)-sign*rate*k*dk*n2+sign*q*s*ds*n1)/365
        rows.append([r['Case'],kind,price,delta,gamma,theta,s*ds*density*root/100,sign*k*t*dk*n2/100])
save(['Case','Type','Price','Delta','Gamma','Theta per calendar day','Vega per vol point','Rho per rate point'],rows)
