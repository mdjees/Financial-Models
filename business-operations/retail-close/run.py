"""Reconcile three GBP exports using Python's built-in SQLite driver."""
from pathlib import Path
from datetime import date
import sqlite3, csv
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
def export(db, folder, name, query):
    cur=db.execute(query)
    with (folder/name).open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f);writer.writerow([c[0] for c in cur.description]);writer.writerows(cur)

def run():
    out=ROOT/'outputs';out.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=out) as tmp:
        stage=Path(tmp);db=sqlite3.connect(stage/'reconciliation.sqlite')
        try:
            db.execute('CREATE TABLE records(system TEXT,record_id TEXT,invoice_ref TEXT,customer TEXT,doc_date TEXT,amount_pence INTEGER,PRIMARY KEY(system,record_id))')
            controls=[]
            for source in ['billing','crm','erp']:
                count=total=0
                with (ROOT/'inputs'/f'{source}.csv').open(encoding='utf-8-sig',newline='') as f:
                    for row in csv.DictReader(f):
                        ref=row['invoice_ref']; rid=row['record_id'].strip()
                        if not ref.strip() or not rid: raise ValueError(f'{source} has an empty reference or record ID')
                        day=date.fromisoformat(row['doc_date']).isoformat()
                        amount=int(row['amount_pence'])
                        db.execute('INSERT INTO records VALUES(?,?,?,?,?,?)',(source,rid,ref,row['customer'].strip(),day,amount))
                        count+=1;total+=amount
                controls.append((source,count,total))
            db.executescript((ROOT/'sql/reconcile.sql').read_text())
            db.execute('CREATE TABLE controls(system, input_rows, input_pence, output_rows, output_pence)')
            for (source,count,total),(ncol,acol) in zip(controls,[('billing_n','billed_pence'),('crm_n','booked_pence'),('erp_n','posted_pence')]):
                nr,amt=db.execute(f'SELECT coalesce(sum({ncol}),0),coalesce(sum({acol}),0) FROM comparison').fetchone()
                if (nr,amt)!=(count,total): raise ValueError(f'Control failure for {source}')
                db.execute('INSERT INTO controls VALUES(?,?,?,?,?)',(source,count,total,nr,amt))
            export(db,stage,'controls.csv','SELECT * FROM controls')
            export(db,stage,'reconciliation.csv',"SELECT *, CASE WHEN issues='' THEN 'Matched' ELSE 'Review' END AS status FROM comparison ORDER BY ref")
            export(db,stage,'exceptions.csv',"SELECT * FROM comparison WHERE issues<>'' ORDER BY max(abs(crm_minus_billing_pence),abs(erp_minus_billing_pence)) DESC,ref")
            counts=db.execute("SELECT count(*),sum(issues=''),sum(issues<>'') FROM comparison").fetchone()
            db.commit()
        finally: db.close()
        for path in stage.iterdir(): path.replace(out/path.name)
    print('References: %s | Matched: %s | Review: %s'%counts)
if __name__=='__main__':run()
