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
db = sqlite3.connect(':memory:')
for name, schema in {'invoices': 'invoice TEXT PRIMARY KEY,amount INTEGER', 'payments': 'payment TEXT PRIMARY KEY,invoice TEXT,amount INTEGER'}.items():
    db.execute(f'CREATE TABLE {name} ({schema})')
    columns = [field[1] for field in db.execute(f'PRAGMA table_info({name})')]
    records = read(name)
    for line, row in enumerate(records, 2):
        try:
            valid = all(row[key].strip() for key in columns) and int(row['amount']) > 0
        except (AttributeError, TypeError, ValueError):
            valid = False
        if not valid:
            raise ValueError(f'{name}.csv line {line}: supply all IDs and a positive whole-rupee amount.')
    if records:
        slots = ','.join('?' for _ in records[0])
        db.executemany(f'INSERT INTO {name} VALUES ({slots})', [tuple(row[key].strip() or None for key in columns) for row in records])
cursor = db.execute((base / 'query.sql').read_text(encoding='utf-8'))
save([field[0] for field in cursor.description], cursor.fetchall())
