# Method and worked examples

## Run the calculation in VS Code
1. Choose File → Open Folder and select this project folder. Click run.py in Explorer on the left.
2. Choose Terminal → New Terminal. On Windows type **py run.py** and press Enter. The script uses the Python standard library.
3. Open results.csv. Each run replaces this output. Close the CSV in Excel before running again. To rebuild by hand, create a blank Python file beside the inputs and type the listing at the end of this guide, one block at a time.

## Rebuild the Excel view
1. In Excel choose Blank workbook. Rename Sheet1 **Analysis**. Starting in A1, enter these headings from left to right: Segment, Concern, Respondents, Valid intent, High intent, Missing intent.
2. Copy the blue inputs from the supplied model into the same locations. Dark calculated cells are the ones to rebuild. Use Formulas → Show Formulas in the original to inspect any row.
3. Copy the rows from results.csv, including the headings, into A1. Use Data → Filter to inspect one category at a time.

The workbook contains the worked output. After editing an input CSV, run the script and paste the new results.csv over the rows in Excel. Resize the chart range if the number of rows changes.

## Open or rebuild the Power BI dashboard
Keep Dashboard.pbip beside both Dashboard folders. Open it with Power BI Desktop for Windows. Choose Home → Refresh to load the embedded practice data. Select a category in the slicer and inspect the detail rows.

To reproduce the report manually, open a blank report. Choose Home → Get data → Text/CSV → results.csv → Load. In the Data pane rename the imported table **Review**. Choose Modeling → New measure and enter **High intent percent = 100 * DIVIDE(SUM(Review[High intent]), SUM(Review[Valid intent]))**. Add a clustered bar chart: drag **Concern** to its category axis and **High intent percent** to its value axis. Add a slicer using **Concern** and a table with the detail columns. Click a bar to cross-filter. Save as a PBIX. This CSV-linked version will pick up new results when you click Refresh. The supplied portable project embeds the original sample.

## Reproduce the questionnaire
Ask for employment segment, the single biggest purchase concern, and purchase likelihood on a scale of 1 (very unlikely) to 5 (very likely). Use one anonymous ID per respondent. Count 4 and 5 as high intent. Four of 80 records omit intent, so the overall denominator is 76. Calculate percentages from summed counts when combining segments. Use the slicer to compare concerns. These generated answers demonstrate the workflow; they cannot establish consumer preferences in India.

