"""Generate entirely fictional GBP exports, including one credit every ten rows."""
from pathlib import Path
import csv
folder=Path(__file__).parent/'inputs'
folder.mkdir(exist_ok=True)
for system in ['crm','billing','erp']:
    with (folder/(system+'.csv')).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['record_id','invoice_ref','customer','doc_date','amount_pence'])
        for i in range(1,101):
            if (system,i) in [('erp',1),('crm',3)]: continue
            amount=(1000+i*137)*(-1 if i%10==0 else 1)
            if system=='erp' and i==4: amount+=250
            customer='' if i in (6,7) else f'DEMO-{i%31}'
            day=15 if system=='crm' and i==5 else 10
            for j in range(2 if system=='erp' and i==2 else 1):
                w.writerow([f'{system}-{i}-{j}',f'SIM-{i:03}',customer,f'2025-03-{day}',amount])
