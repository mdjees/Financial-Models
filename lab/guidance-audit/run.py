"""Parse fictional revenue growth commitments, then compare with realised growth."""
from pathlib import Path
import re, csv
folder = Path(__file__).resolve().parent
pattern = re.compile(r'FY(\d{2}) revenue growth (of |at least )(-?\d+(?:\.\d+)?)(?:%? to (-?\d+(?:\.\d+)?))?%', re.I)
with (folder/'inputs.csv').open() as f:
    rows = list(csv.DictReader(f))
with (folder/'results.csv').open('w', newline='') as f:
    out = csv.writer(f)
    out.writerow(['year','sample','low_pct','high_pct','actual_pct','outside_range_pp','decision'])
    for row in rows:
        year = int(row['year'])
        actual = float(row['growth'])
        m = pattern.search(row['statement'])
        sample = 'held out' if year > 2022 else 'development'
        if not m or year != 2000 + int(m[1]):
            out.writerow([year,sample,'','',actual,'','manual review'])
            continue
        low = float(m[3])
        high = float(m[4]) if m[4] else None
        assert high is None or low <= high
        if not high and m[2].lower() == 'of ':
            high = low
        gap = min(0, actual-low) + (max(0, actual-high) if high is not None else 0)
        out.writerow([year,sample,low,high,actual,round(gap,3),
                      'below' if gap < 0 else 'above' if gap > 0 else 'met'])
assert pattern.search('FY24 revenue growth of -2% to 1%')[4] == '1'
assert not pattern.search('FY24 revenue growth is encouraging')
