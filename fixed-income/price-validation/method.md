# Method and worked examples

## Run the calculation in VS Code
1. Choose File → Open Folder and select this project folder. Click run.py in Explorer on the left.
2. Choose Terminal → New Terminal. On Windows type **py run.py** and press Enter. The script uses the Python standard library.
3. Open results.csv. Each run replaces this output. Close the CSV in Excel before running again. To rebuild by hand, create a blank Python file beside the inputs and type the listing at the end of this guide, one block at a time.

## Rebuild the Excel view
1. In Excel choose Blank workbook. Rename Sheet1 **Analysis**. Starting in A1, enter these headings from left to right: Bond, Face, Coupon, Years, Yield, Units, Price, Price +1bp, Price -1bp, DV01, Mod duration, Convexity, Dealer mark, Age in days, Review.
2. Copy the blue inputs from the supplied model into the same locations. Dark calculated cells are the ones to rebuild. Use Formulas → Show Formulas in the original to inspect any row.
3. Enter the following formulas. Drag the small square on the lower-right corner of the first formula down the column where indicated.

- G2: =-PV(E2,D2,B2*C2,B2). Fill through row 4.
- H2: =-PV(E2+0.0001,D2,B2*C2,B2). Fill through row 4.
- I2: =-PV(E2-0.0001,D2,B2*C2,B2). Fill through row 4.
- J2: =(I2-H2)/2. Fill through row 4.
- K2: =J2/G2/0.0001. Fill through row 4.
- L2: =(I2+H2-2*G2)/G2/0.0001^2. Fill through row 4.
- O2: =IF(OR(N2<0,N2>2),"Review date ", "")&IF(ABS(M2-G2)>0.5,"Review price",IF(AND(N2>=0,N2<=2),"Pass","")). Fill through row 4.
4. Select the Bond and Price columns (hold Ctrl for separate ranges). Choose Insert → Column chart. Title it **Independent price per 100**.

Filter Decision to review breaks. Trace the independent price to holdings.csv and the mark to quotes.csv. A difference above 0.50 per 100 triggers review. Quotes older than two calendar days or dated after April 30 also trigger review. Correct one mark and rerun; a stale date should still be flagged.

Convention: fictional non-callable annual coupon bonds, settlement on a coupon date immediately after payment, whole years remaining, no accrued interest. Rates are decimal inputs. One basis point is 0.0001.

