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
1. In Excel choose Blank workbook. Rename Sheet1 **Analysis**. Starting in A1, enter these headings from left to right: invoice, billed, receipts, balance, status.
2. Copy the blue inputs from the supplied model into the same locations. Dark calculated cells are the ones to rebuild. Use Formulas → Show Formulas in the original to inspect any row.
3. Copy the rows from results.csv, including the headings, into A1. Use Data → Filter to inspect one category at a time.

The workbook contains the worked output. After editing an input CSV, run the script and paste the new results.csv over the rows in Excel. Resize the chart range if the number of rows changes.

Amounts are whole rupees. Aggregate payments by invoice before joining: A01 has two receipts but only one bill. Confirm A01 closes at zero, A02 remains ₹1,000 open, and X01 has no invoice. Edit the allocation on P05 and rerun to see both affected references. Keep the bank payment ID unique so a reimport cannot silently double-count cash.

