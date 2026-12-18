"""Three- and five-factor DuPont analysis. Run with Python 3.8+."""
import csv
from pathlib import Path
from math import isclose

folder = Path(__file__).resolve().parent
with (folder/'data.csv').open() as f:
    data = list(csv.DictReader(f))
panel = {(r['ticker'],int(r['year'])): {k:int(v) for k,v in r.items()
          if k not in ('ticker','year')} for r in data}
assert len(panel)==len(data)==48
assert all(r['total_assets']==r['total_liabilities'] for r in panel.values())
assert panel['BRITANNIA',2026]['sales']==round(19151.59)
assert panel['BRITANNIA',2025]['sales']==round(17942.67)

def equity(row):
    return row['equity_capital'] + row['reserves']

with (folder/'results.csv').open('w',newline='') as f:
    out = csv.writer(f)
    out.writerow('ticker year avg_assets avg_equity margin turnover multiplier tax_retention interest_retention pre_interest_margin roe_3 roe_5 roe_direct margin_pp turnover_pp multiplier_pp'.split())
    for ticker in ['HINDUNILVR','BRITANNIA','DABUR','ITC']:
        prior = None
        for year in range(2016,2027):
            prev, r = panel[ticker,year-1], panel[ticker,year]
            a = (prev['total_assets'] + r['total_assets'])/2
            e = (equity(prev) + equity(r))/2
            s,n,p = r['sales'], r['net_profit'], r['profit_before_tax']
            b = p + r['interest']
            assert min(a,e,s,p,b)>0
            m,t,l = n/s, s/a, a/e
            tax, interest, pre = n/p,p/b,b/s
            roe = n/e
            assert isclose(m*t*l,roe) and isclose(tax*interest*pre*t*l,roe)
            bridge = ['']*3
            if prior:
                # Substitute one factor at a time, holding the remaining factors fixed.
                m0,t0,l0 = prior
                bridge = [100*(m-m0)*t0*l0,100*m*(t-t0)*l0,100*m*t*(l-l0)]
                assert isclose(sum(bridge),100*(roe-m0*t0*l0),abs_tol=1e-9)
            prior = m,t,l
            vals = [a,e,m,t,l,tax,interest,pre,m*t*l,tax*interest*pre*t*l,roe,*bridge]
            out.writerow([ticker,year]+[round(v,8) if v!='' else v for v in vals])
print('44 ROE reconciliations and 40 annual bridges passed.')
