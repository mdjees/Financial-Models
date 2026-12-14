# Indian banks on the June 2025 RBI decision day

On 6 June 2025 the RBI announced a 50 bp repo rate cut to 5.5% and a phased 100 bp cash reserve ratio cut. Bank stocks, measured by Nifty Bank, gained 1.47%, beating Nifty 50 by 45 bp. Private banks led the broader banking index by 32 bp. Realty gained more than either bank basket.

The extra ₹450 per ₹1 lakh is a hypothetical one-session comparison before costs. The code subtracts the broad index return multiplied by assumed betas of 0.8, 1 and 1.2. Bank excess returns remain positive in all three cases. Break-even beta is the ratio of sector to market returns under zero intercept. Previous closes are approximate because published percentage moves are rounded.

A single close-to-close observation cannot isolate a policy effect. News about reserves, concurrent market moves and bank exposure in the benchmark all matter. A follow-up test would use multiple meetings, a pre-event beta estimation window and measured policy surprises.

## Reproduce

Run `python run.py` with Python 3.10+ in this folder. Uses the standard library. The script reads [inputs](inputs.csv), checks the calculations and overwrites [results](results.csv). Outputs retain up to four decimal places.

## Sources

- [Market closing data, 6 June](https://investmentoronline.com/Downloads/Reports/EQ_Daily_6_06_2025_3266.pdf)
- [Policy details and day context, IANS](https://www.sakshipost.com/news/market-cheers-rbi-s-mega-decisions-nifty-closes-above-25000-416044)
