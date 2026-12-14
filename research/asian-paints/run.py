import csv
from pathlib import Path

base = Path(__file__).resolve().parent
with (base/'inputs.csv').open(encoding='utf-8') as source:
    data = list(csv.reader(source))[1:]

header = 'period,scenario,sales,ebitda,other_income,interest,depreciation,pbt,net_profit,fixed_plus_cwip,investments,other_assets_incl_cash,equity,debt,other_liabilities,cfo,cfi,cff,cash_change,balance_check,ebitda_margin_pct'
rows = []
for year,*obs in data:
    values = list(map(float,obs))
    sales,op,other,interest,dep,pbt,pat,plant,inv,assets,eq,debt,liab,cfo,cfi,cff = values
    assert abs(op+other-interest-dep-pbt) <= 1
    assert plant+inv+assets == eq+debt+liab
    rows.append([year,'Actual',*values,cfo+cfi+cff,0,100*op/sales])
assert year == 'FY26'
for case,growth,margin in [('Downside',.02,.17),('Base',.06,.19),('Upside',.10,.21)]:
    revenue, fixed, balance, capital = sales, plant, assets, eq
    for period in ('FY27E','FY28E','FY29E'):
        net_wc_investment = revenue*growth*.15
        revenue *= 1+growth
        profit = revenue*margin
        depreciation = .10*fixed
        finance = .06*debt
        pretax = profit + other - finance - depreciation
        earnings = pretax - max(0,pretax)*.27
        operations = earnings + depreciation - net_wc_investment
        investing = -.05*revenue
        financing = -.60*max(0,earnings)
        cash_change = operations + investing + financing
        fixed += -investing - depreciation
        balance += net_wc_investment + cash_change
        capital += earnings + financing
        check = fixed+inv+balance-capital-debt-liab
        assert abs(check) < 1e-6
        rows.append([period,case,revenue,profit,other,finance,depreciation,pretax,earnings,fixed,inv,balance,capital,debt,liab,operations,investing,financing,cash_change,check,100*margin])

with (base/'results.csv').open('w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(header.split(','))
    for record in rows:
        assert len(record) == len(header.split(','))
        writer.writerow([round(v, 4) if isinstance(v, float) else v for v in record])
