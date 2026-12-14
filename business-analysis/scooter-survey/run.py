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

groups = {}
seen = set()
for row in read('responses'):
    if row['ID'] in seen: raise ValueError('Duplicate respondent '+row['ID'])
    seen.add(row['ID'])
    scores = groups.setdefault((row['Segment'],row['TopConcern']),[])
    if row['Intent']:
        value = int(row['Intent'])
        if not 1<=value<=5: raise ValueError('Intent must be 1 to 5')
        scores.append(value)
    else:
        scores.append(None)
rows = []
for (segment,concern),scores in sorted(groups.items()):
    valid = [v for v in scores if v is not None]
    high = sum(v>=4 for v in valid)
    rows.append([segment,concern,len(scores),len(valid),high,len(scores)-len(valid)])
save(['Segment','Concern','Respondents','Valid intent','High intent','Missing intent'],rows)
