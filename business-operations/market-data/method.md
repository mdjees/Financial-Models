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

Use universe.csv as the list of names expected each day. The SQL groups duplicate observations before comparing each name with its previous observed close. AAA jumped from 102 to 140. Investigate corporate actions before calling this an error. BBB has two observations; resolve the duplicate at source. Replace 140 with 104, rerun, and check AAA changes to Pass. To change the review date, edit both date literals in query.sql.

