"""Run with Python 3.10 or later. No dependencies or network required."""
import csv
from pathlib import Path
from statistics import correlation, median

base = Path(__file__).resolve().parent
with (base / "data.csv").open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len({r["issuer"] for r in rows}) == 20
sample = []
for r in rows:
    issuer = r["issuer"]
    demand, price = float(r["subscription_x"]), int(r["offer_inr"])
    assert price > 0 and demand > 0 and float(r["size_inr_bn"]) > 0
    if not r["first_close_inr"]:
        assert not r["reported_pct"]
        print("Missing at report date:", issuer)
        continue
    gain = int(r["reported_pct"])
    estimate = (int(r["first_close_inr"]) / price - 1) * 100
    # Allow half a rupee of close rounding and half a point of return rounding.
    assert abs(estimate - gain) <= 50 / price + 0.50001, issuer
    sample.append((issuer, demand, gain, estimate))
assert len(sample) == 18

def ranks(x):
    """One-based ranks with ties assigned their average."""
    return [1 + sum(v < t for v in x) + (x.count(t) - 1) / 2 for t in x]

def rho(group, col=2):
    return correlation(ranks([r[1] for r in group]), ranks([r[col] for r in group]))

cut = median(r[1] for r in sample)
with (base / "results.csv").open("w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["issuer", "subscription_x", "reported_pct", "price_check_pct", "half"])
    for name, demand, gain, check in sorted(sample, key=lambda x: x[1]):
        out.writerow([name, demand, gain, round(check, 3), "upper" if demand > cut else "lower"])
with (base / "sensitivity.csv").open("w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["sample", "n", "median_demand_x", "median_gain_pct", "spearman_rho"])
    for label, group, col in [
        ("All complete", sample, 2),
        ("Lower half", [r for r in sample if r[1] <= cut], 2),
        ("Upper half", [r for r in sample if r[1] > cut], 2),
        ("Exclude highest gain", [r for r in sample if r != max(sample, key=lambda x:x[2])], 2),
        ("Exclude InvIT", [r for r in sample if "InvIT" not in r[0]], 2),
        ("Use price estimates", sample, 3)
    ]:
        out.writerow([label, len(group), round(median(r[1] for r in group), 2),
                      round(median(r[col] for r in group), 3), round(rho(group, col), 4)])
print("Median subscription", round(cut, 2))
print((base / "sensitivity.csv").read_text())
