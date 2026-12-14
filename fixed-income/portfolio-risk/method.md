# Method and worked examples

## Run the calculation in VS Code
1. Choose File → Open Folder and select this project folder. Click run.py in Explorer on the left.
2. Choose Terminal → New Terminal. On Windows type **py run.py** and press Enter. The script uses the Python standard library.
3. Open results.csv. Each run replaces this output. Close the CSV in Excel before running again. To rebuild by hand, create a blank Python file beside the inputs and type the listing at the end of this guide, one block at a time.

## Rebuild the Excel view
1. In Excel choose Blank workbook. Rename Sheet1 **Analysis**. Starting in A1, enter these headings from left to right: Bond, Face, Coupon, Years, Yield, Units, Price, Price +1bp, Price -1bp, DV01, Mod duration, Convexity, Value INR, Weight, Position DV01, PnL +100bp, Duration contribution.
2. Copy the blue inputs from the supplied model into the same locations. Dark calculated cells are the ones to rebuild. Use Formulas → Show Formulas in the original to inspect any row.
3. Enter the following formulas. Drag the small square on the lower-right corner of the first formula down the column where indicated.

- G2: =-PV(E2,D2,B2*C2,B2). Fill through row 4.
- H2: =-PV(E2+0.0001,D2,B2*C2,B2). Fill through row 4.
- I2: =-PV(E2-0.0001,D2,B2*C2,B2). Fill through row 4.
- J2: =(I2-H2)/2. Fill through row 4.
- K2: =J2/G2/0.0001. Fill through row 4.
- L2: =(I2+H2-2*G2)/G2/0.0001^2. Fill through row 4.
- M2: =F2*G2. Fill through row 4.
- N2: =M2/SUM($M$2:$M$4). Fill through row 4.
- O2: =J2*F2. Fill through row 4.
- P2: =(-PV(E2+0.01,D2,B2*C2,B2)-G2)*F2. Fill through row 4.
- Q2: =K2*N2. Fill through row 4.
4. Select the Bond and Position DV01 columns (hold Ctrl for separate ranges). Choose Insert → Column chart. Title it **Position DV01**.

Multiply price by units before calculating weights. Sum weights to check they equal one. Add position DV01 for the portfolio exposure. The last column adds up to portfolio duration. Change Govt C units to 300; its share of risk should increase. Compare exact 100bp P&L with minus 100 times DV01 to see the curvature effect.

Convention: fictional non-callable annual coupon bonds, settlement on a coupon date immediately after payment, whole years remaining, no accrued interest. Rates are decimal inputs. One basis point is 0.0001.

