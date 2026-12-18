"""Peer comparison using Python 3.9+ and the standard library."""
import csv
from pathlib import Path

folder = Path(__file__).resolve().parent
periods = ['Q4FY24','Q1FY25','Q2FY25','Q3FY25','Q4FY25']
with (folder/'data.csv').open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 10
with (folder/'results.csv').open('w',newline='') as f:
    writer = csv.writer(f)
    writer.writerow('firm quarter gov_check_gap_cr margin_pct adj_ebitda_inr_per_order gov_growth_pct store_growth_pct net_stores volume_effect_cr basket_effect_cr rounding_cr margin_change_bp'.split())
    for name in ['Blinkit','Instamart']:
        panel = [row for row in rows if row['firm']==name]
        assert [row['quarter'] for row in panel] == periods
        prev = None
        for row in panel:
            gov, orders, aov, stores, profit, reported = map(float,list(row.values())[2:])
            assert min(gov,orders,aov,stores)>0
            gap = gov - orders*aov/10
            margin = profit/gov*100
            assert abs(gap)/gov < .002 and abs(margin-reported) < .1
            result = [name,row['quarter'],gap,margin,profit*10/orders]
            if prev:
                g,q,p,s,m = prev
                volume = (orders-q)*p/10
                basket = orders*(aov-p)/10
                residual = gov-g-volume-basket
                assert abs(residual - (gap-(g-q*p/10))) < 1e-6
                result += [(gov/g-1)*100,(stores/s-1)*100,int(stores-s),
                           volume,basket,residual,(margin-m)*100]
            else:
                result += ['']*7
            writer.writerow([round(x,4) if isinstance(x,float) else x for x in result])
            prev = gov,orders,aov,stores,margin
