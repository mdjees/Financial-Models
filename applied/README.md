# Applied financial and data analysis

Twelve independent studies with selected data extracts, source links, working code and interview exercises. Start with the business question and try the calculation before opening the answer.

[Excel practice workbook](Practice.xlsx) · [Source register](Sources.csv)

## How to work through one case in five sessions

1. Open its README.md guide and data.csv. Check units, dates and two figures against the linked source. Keep an untouched copy. Write down the question in your own words.
2. Open Excel, choose Data → From Text/CSV and import data.csv. Keep labels as text. Check that percentages are in the units described in the guide. Work through one row by hand and extend the formulas.
3. Compare your results with results.csv. To reproduce the Python version, open the project folder in VS Code, choose Terminal → New Terminal and run the command in the guide. Use Python 3.11 or newer. On Windows you can replace python with py. On macOS or Linux try python3. Only case 10 requires NumPy.
4. Do the case-specific exercise. Change one input at a time. Record which conclusion survives and which fails. The workbook contains selected calculations, with its own row numbers. Start from the CSV for the full rebuild.
5. Give a 60-second answer covering the question, source, calculation, result and one limitation. Only describe steps you have personally completed. Rewrite the conclusion in your own words.

The Python scripts regenerate output CSVs in place. Save personal edits separately. Source extracts contain the observations used here. Original reports and raw clickstream logs are not bundled. The optional ordered funnel exercise needs the original events.csv download. The solar and inventory exercises include explicitly hypothetical inputs.

## Studies in learning order

1. [Britannia’s return on equity](01-dupont/) · Equity research  
   Britannia had the lowest FY26 margin among four peers and the highest ROE proxy at 53.63%. Asset turnover helps explain why.

2. [The missing 16 days at V-Mart](02-working-capital/) · Financial analysis  
   Inventory fell by 24 days in FY26. Paying suppliers 16 days sooner absorbed most of that improvement.

3. [A solar bid with little room for error](03-capex/) · Financial analysis  
   At an assumed 8% hurdle, the Gujrai model leaves just 2.7 paise per kWh above break-even. A downside scenario wipes out that cushion.

4. [What a shopping cart can tell us](04-funnel/) · Data analysis  
   At least 26,003 Retailrocket visitor IDs had a cart event and no recorded purchase. The exact ordered conversion rate needs event timestamps.

5. [Blinkit and Instamart per order](05-industry/) · Industry research  
   Both grew quarterly order value by around 20% in Q4 FY25. Their adjusted EBITDA losses per order differed by about ₹82.

6. [The cost of stocking too little](06-inventory/) · Data analysis  
   Using Swift dispatches as a demand proxy, a higher stock target saved ₹12.73 lakh in a simulated year of kit orders. It also left more kits unused.

7. [When the churn forecast flips](07-churn/) · Data analysis  
   Last year’s quarter predicted T-Mobile churn better in 2024. The previous quarter won in 2025.

8. [IPO demand and first-day gains](08-ipo/) · Markets research  
   Among 18 Indian issues with complete figures, the more subscribed half had a median first-close gain of 43% versus 2% in the other half.

9. [When cash catches up with profit](09-earnings/) · Financial analysis  
   Infosys generated less operating cash than profit in FY23 and FY24. Adding FY25 took the cumulative ratio above one.

10. [Can the price estimate be trusted?](10-pricing/) · Data analysis  
   The estimated ice cream price effect switched signs when the last six periods were included. Leaving price out reduced forecast error.

11. [Crude oil and paint margins](11-commodities/) · Industry research  
   Removing FY22 weakened the correlation between oil price changes and combined margin changes from −0.77 to −0.49.

12. [Bank shares after rate hikes](12-sectors/) · Markets research  
   Nifty Bank beat the five-sector average by 7.27 percentage points in four hiking years on average. In the following years it trailed by 5.45 points.

