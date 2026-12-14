"""Synthetic subscription cohorts in INR. Compare like-for-like customer ages."""
from pathlib import Path
import csv, random, statistics
rng = random.Random(402)
folder = Path(__file__).resolve().parent
with (folder/'results.csv').open('w', newline='') as f:
    out = csv.writer(f)
    out.writerow(['cohort','customers','observed_months','cac_inr','estimated_6m_ltv',
                  'observed_6m_ltv','payback_month_by_6','observed_ltv_cac','abs_error'])
    train, errors = [], []
    for month in range(1, 17):
        customers = 150
        live = customers
        cac = 720 if month < 5 else 850
        months = min(6, 17-month)
        history = []
        for age in range(months):
            if age:
                p = 0.87 if month < 5 else 0.79
                live = sum(rng.random() < p for _ in range(live))
            history.append(live)
        if month <= 4:
            train.append(history)
            pred = ''
        else:
            rate = sum(sum(h[1:]) for h in train)/sum(sum(h[:-1]) for h in train)
            pred = round(sum(220 * rate**t for t in range(6)), 2)
        actual = round(sum(history)*220/customers,2) if months == 6 else ''
        payback = next((i for i in range(1,months+1) if sum(history[:i])*220 >= cac*customers),None)
        error = round(abs(actual-pred),2) if actual and pred else ''
        if error != '':
            errors.append(error)
        out.writerow([f'2024-{month:02d}' if month <= 4 else f'2025-{month-4:02d}',customers,months,cac,pred,actual,
                      payback or ('unrecovered' if months==6 else 'pending'),
                      round(actual/cac,3) if actual else '',error])
assert len(errors) == 7
print('Holdout MAE', round(statistics.mean(errors),2))
