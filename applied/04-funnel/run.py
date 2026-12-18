"""Audit the published event totals, then optionally test the ordered path."""
import csv
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
total = 1_407_580
with (base / 'data.csv').open() as f:
    counts = {event: tuple(map(int, values)) for event, *values in list(csv.reader(f))[1:]}
assert list(counts) == ['view', 'addtocart', 'transaction']
assert sum(n for n, _, _ in counts.values()) == 2_756_101
with (base / 'results.csv').open('w', newline='') as f:
    out = csv.writer(f)
    out.writerow(['event', 'visitor_reach_pct', 'events_per_active_visitor', 'event_share_pct'])
    for event, (n, visitors, items) in counts.items():
        assert 0 < visitors <= min(total, n) and 0 < items <= n
        out.writerow([event, round(100*visitors/total, 4), round(n/visitors, 4),
                      round(100*n/2_756_101, 4)])
cart, buyers = counts['addtocart'][1], counts['transaction'][1]
print((base / 'results.csv').read_text())
print('IDs without a view:', total - counts['view'][1])
print('At least this many cart IDs lack a recorded transaction:', cart - buyers)
print(f'Upper bound on cart IDs purchasing later: {100*buyers/cart:.2f}%')

# Optional full-file check. Three passes keep memory independent of view count.
if len(sys.argv) > 1:
    def read_events():
        with open(sys.argv[1], encoding='utf-8-sig', newline='') as f:
            for row in csv.DictReader(f):
                yield int(row['visitorid']), row['event'], int(row['timestamp'])

    # Keep every visitor with a cart. Find their earliest view, then any
    # cart strictly after a view. A transaction must be strictly later again.
    carts = set()
    latest_buy = {}
    rows = dict.fromkeys(counts, 0)
    for person, event, t in read_events():
        rows[event] += 1
        if event == 'addtocart':
            carts.add(person)
        elif event == 'transaction':
            latest_buy[person] = max(t, latest_buy.get(person, -1))
    assert rows == {event: x[0] for event, x in counts.items()}
    assert len(carts) == cart and len(latest_buy) == buyers
    first_view = {}
    for person, event, t in read_events():
        if person in carts and event == 'view':
            first_view[person] = min(t, first_view.get(person, t))
    qualified, converted = set(), set()
    for person, event, t in read_events():
        if event == 'addtocart' and first_view.get(person, t) < t:
            qualified.add(person)
            if t < latest_buy.get(person, -1):
                converted.add(person)
    print('View then cart:', len(qualified), 'then purchase:', len(converted))
    print('Ordered completions / all cart IDs:', len(converted) / cart)
