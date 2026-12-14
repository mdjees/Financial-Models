# Method and worked examples

## Rebuild the Excel view
1. In Excel choose Blank workbook. Rename Sheet1 **Analysis**. Starting in A1, enter these headings from left to right: Vendor, Invoice, Due date, Gross INR, Applied INR, Statement open INR, Days overdue, Open INR, Bucket, Statement gap INR.
2. Copy the blue inputs from the supplied model into the same locations. Dark calculated cells are the ones to rebuild. Use Formulas → Show Formulas in the original to inspect any row.
3. Enter the following formulas. Drag the small square on the lower-right corner of the first formula down the column where indicated.

- G2: =MAX(0,DATE(2025,4,30)-IF(ISNUMBER(C2),C2,DATE(LEFT(C2,4),MID(C2,6,2),RIGHT(C2,2)))). Fill through row 7.
- H2: =D2-E2. Fill through row 7.
- I2: =IF(H2=0,"Closed",IF(G2=0,"Current",IF(G2<=30,"1–30",IF(G2<=60,"31–60",IF(G2<=90,"61–90","91+"))))). Fill through row 7.
- J2: =H2-F2. Fill through row 7.
4. Select the Invoice and Open INR columns (hold Ctrl for separate ranges). Choose Insert → Column chart. Title it **Outstanding by invoice**.

## Open or rebuild the Power BI dashboard
Keep Dashboard.pbip beside both Dashboard folders. Open it with Power BI Desktop for Windows. Choose Home → Refresh to load the embedded practice data. Select a category in the slicer and inspect the detail rows.

To reproduce the report manually, open a blank report. Choose Home → Get data → Text/CSV → results.csv → Load. In the Data pane rename the imported table **Review**. Choose Modeling → New measure and enter **Open amount = SUM(Review[Open INR])**. Add a clustered bar chart: drag **Bucket** to its category axis and **Open amount** to its value axis. Add a slicer using **Bucket** and a table with the detail columns. Click a bar to cross-filter. Save as a PBIX. This CSV-linked version will pick up new results when you click Refresh. The supplied portable project embeds the original sample.

## Review at 30 April 2025
Treat an invoice due on the review date as current. Applied cash reduces the open balance; a fully settled bill belongs in Closed regardless of age. The six bills have ₹48,000 outstanding. Increase the applied amount on invoice 003 by ₹1,000. The open total should fall to ₹47,000. Compare the ledger open balance with the supplier’s statement for the same invoice. For 004 the ledger says ₹10,000 and the statement says ₹11,000. Investigate the ₹1,000 difference before releasing cash. This sample assumes the same references exist on both sides. To refresh the CSV-linked dashboard, save the edited Analysis sheet as results.csv in a practice copy. The workbook accepts Excel dates and ISO date text such as 2025-04-30.
