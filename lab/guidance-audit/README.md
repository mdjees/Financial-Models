# Management guidance | Promise versus delivery

**FY23 revenue growth missed the lower bound by 2.5 percentage points.** FY24 cleared a minimum, FY25 required manual review and FY26 exceeded the range. Among the three scorable later statements, two met or exceeded the minimum.

Run `python run.py` with standard Python 3.10+. [Synthetic statements](inputs.csv) pair each fictional annual forecast with a subsequent outcome. The regex parses year, metric, bounds and signed percentages. A minimum has no ceiling. [Results](results.csv) report signed distance to the closest breached bound, with zero inside the range.

2019–22 illustrate the parser rules and 2023–26 are later demonstration cases. The rules only cover the English templates shown. Review exceptions, revisions, negations and changes in accounting scope manually. A missed projection alone cannot establish intent or dishonesty.
