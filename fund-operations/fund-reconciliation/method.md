# Method and worked examples

## Rebuild the SQL step by step
1. Open the input CSV files side by side. Circle the field shared by the sources. Check whether one reference can occur several times.
2. Open query.sql in VS Code. The named sections after WITH build temporary result sets. Read them from top to bottom, then follow the final SELECT to see how each result is classified.
3. To inspect a stage, copy query.sql to a backup. Keep its WITH definitions and temporarily replace the final SELECT with SELECT * FROM the stage name. Run py run.py and inspect results.csv.
4. Restore the original query and run again before opening the finished workbook or sharing output.

## Run the calculation in VS Code
1. Choose File → Open Folder and select this project folder. Click run.py in Explorer on the left.
2. Choose Terminal → New Terminal. On Windows type **py run.py** and press Enter. The script uses the Python standard library.
3. Open results.csv. Each run replaces this output. Close the CSV in Excel before running again. To rebuild by hand, create a blank Python file beside the inputs and type the listing at the end of this guide, one block at a time.

## Rebuild the Excel view
1. In Excel choose Blank workbook. Rename Sheet1 **Analysis**. Starting in A1, enter these headings from left to right: ref, expected_cash, cash, expected_units, units, status.
2. Copy the blue inputs from the supplied model into the same locations. Dark calculated cells are the ones to rebuild. Use Formulas → Show Formulas in the original to inspect any row.
3. Copy the rows from results.csv, including the headings, into A1. Use Data → Filter to inspect one category at a time.

The workbook contains the worked output. After editing an input CSV, run the script and paste the new results.csv over the rows in Excel. Resize the chart range if the number of rows changes.

The amount on every order is positive. Assign a minus sign for redemptions, then divide by the dealing NAV. Start with T02: ₹3,000 / ₹25 gives 120 units redeemed. The confirmation has −119, so one unit is missing. Check T04 and T05 to see why the SQL starts with references from both systems. Fix T02 in confirmations.csv and confirm only that break clears. This exercise assumes no fees, taxes or switches.

