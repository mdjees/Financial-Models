"""Retail cash conversion cycles. Run with Python 3.8+."""
import csv
from pathlib import Path
from itertools import product

folder = Path(__file__).resolve().parent
with (folder/'data.csv').open() as f:
    rows = list(csv.DictReader(f))
panel = {(r['ticker'],int(r['year'])): tuple(int(r[k]) for k in
         ['sales','debtor_days','inventory_days','days_payable','cash_conversion_cycle']) for r in rows}
assert len(panel)==len(rows)==36
assert panel['DMART',2026][0]==66968 and panel['DMART',2025][0]==57790
with (folder/'results.csv').open('w',newline='') as f, (folder/'scenarios.csv').open('w',newline='') as g:
    out,sims = csv.writer(f),csv.writer(g)
    out.writerow('ticker year calculated_ccc source_ccc rounding_gap debtor_change inventory_change payable_effect calculated_change source_change'.split())
    sims.writerow('ticker year assumed_cost_share inventory_days_cut assumed_funding_rate cash_freed_cr annual_interest_if_debt_repaid_cr'.split())
    for ticker in ['DMART','TRENT','VMART']:
        for year in range(2015,2027):
            sales,d,i,p,c = panel[ticker,year]
            calc = d+i-p
            assert abs(calc-c)<=1 and sales>0 and min(d,i,p)>=0
            changes = ['']*5
            if year>2015:
                _,d0,i0,p0,c0 = panel[ticker,year-1]
                changes = [d-d0,i-i0,p0-p,calc-(d0+i0-p0),c-c0]
                assert sum(changes[:3])==changes[3]
            out.writerow([ticker,year,calc,c,calc-c,*changes])
            if year==2026:
                # Inputs below are sensitivity assumptions, not reported data.
                for cost,days,rate in product([.6,.7,.8],[1,3,5],[.08,.10,.12]):
                    assert days<=i
                    cash = sales*cost*days/365
                    sims.writerow([ticker,year,cost,days,rate,round(cash,2),round(cash*rate,2)])
print('36 cycles checked. Wrote 81 scenarios.')
