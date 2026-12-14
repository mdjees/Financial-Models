# Method and worked examples

## Run the calculation in VS Code
1. Choose File → Open Folder and select this project folder. Click run.py in Explorer on the left.
2. Choose Terminal → New Terminal. On Windows type **py run.py** and press Enter. The script uses the Python standard library.
3. Open results.csv. Each run replaces this output. Close the CSV in Excel before running again. To rebuild by hand, create a blank Python file beside the inputs and type the listing at the end of this guide, one block at a time.

## Rebuild the Excel view
1. In Excel choose Blank workbook. Rename Sheet1 **Analysis**. Starting in A1, enter these headings from left to right: Year, Principal lakh, Coupon, Discount, Hazard, Recovery, Maturity, Opening survival, Closing survival, Expected PV lakh.
2. Copy the blue inputs from the supplied model into the same locations. Dark calculated cells are the ones to rebuild. Use Formulas → Show Formulas in the original to inspect any row.
3. Enter the following formulas. Drag the small square on the lower-right corner of the first formula down the column where indicated.

- H2: =(1-E2)^(A2-1). Fill through row 5.
- I2: =H2*(1-E2). Fill through row 5.
- J2: =(I2*B2*C2+IF(A2=G2,I2*B2,0)+H2*E2*B2*F2)/(1+D2)^A2. Fill through row 5.
4. Select the Year and Expected PV lakh columns (hold Ctrl for separate ranges). Choose Insert → Column chart. Title it **Contribution to loan value**.

Sum J2:J5 for the loan value. Terms repeat on each line so the assumptions are visible. Change all four rows together. If maturity changes, extend or shorten the schedule. Default happens before each annual payment, recovery arrives at year end, and coupon stops on default. Discount is an assumed rate separate from the explicit default adjustment. Set hazard to zero and discount equal to coupon: the value should be exactly 100.

