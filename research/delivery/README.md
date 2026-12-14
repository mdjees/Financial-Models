# Zomato and Swiggy | Who kept more of each ₹100 ordered?

Swiggy earned more adjusted revenue per ₹100 of food orders in Q4 FY25 (₹25.41 vs ₹24.64). Zomato retained more as adjusted EBITDA (₹4.38 vs ₹2.89). The gap narrowed from about 273 basis points a year earlier to 149.

At fixed quarterly gross order value (GOV), Swiggy would need roughly ₹110 crore more adjusted EBITDA to match Zomato’s margin. Of the 149 bp gap, 80 bp appears at the contribution line. The remainder reflects the difference between contribution and adjusted EBITDA. Detailed cost data would be needed to assign it to individual expenses.

Inputs use ₹ crore, except contribution margins in percent. Prefixes z and s identify the two businesses. The bridge uses each company’s own adjusted measures, which may differ in treatment of charges. Rounded contribution rates introduce small residuals. These are historical food delivery segments only. The catch-up case holds demand fixed and says nothing about group net profit.

## Reproduce

Run `python run.py` with Python 3.10+ in this folder. Uses the standard library. The script reads [inputs](inputs.csv), checks the calculations and overwrites [results](results.csv). Outputs retain up to four decimal places.

## Sources

- [Eternal shareholder letter, food delivery financial metrics](https://nsearchives.nseindia.com/corporate/ZOMATO_01052025153827_EternalShareholderslettersigned.pdf)
- [Swiggy Q4 FY25 letter, page 6](https://www.swiggy.com/corporate/wp-content/uploads/2025/05/Q4-FY2025-Shareholder-letter.pdf)
