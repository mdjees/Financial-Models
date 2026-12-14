# Method and worked examples

## Rebuild the Excel view
1. In Excel choose Blank workbook. Rename Sheet1 **Analysis**. Starting in A1, enter these headings from left to right: Case, Entry EBITDA, Entry EV/EBITDA, New debt, Fees, Annual EBITDA growth, Years, Exit EV/EBITDA, Annual debt paydown, Sponsor equity, Exit EBITDA, Exit debt, Exit equity, MOIC, Gross IRR.
2. Copy the blue inputs from the supplied model into the same locations. Dark calculated cells are the ones to rebuild. Use Formulas → Show Formulas in the original to inspect any row.
3. Enter the following formulas. Drag the small square on the lower-right corner of the first formula down the column where indicated.

- J2: =B2*C2+E2-D2. Fill through row 4.
- K2: =B2*(1+F2)^G2. Fill through row 4.
- L2: =MAX(0,D2-I2*G2). Fill through row 4.
- M2: =MAX(0,K2*H2-L2). Fill through row 4.
- N2: =M2/J2. Fill through row 4.
- O2: =N2^(1/G2)-1. Fill through row 4.
4. Select the Case and Gross IRR columns (hold Ctrl for separate ranges). Choose Insert → Column chart. Title it **Five-year sponsor IRR**.

## Work through the base bid
Start with ₹160 crore enterprise value and ₹3 crore fees. Borrow ₹70 crore. The sponsor writes a ₹93 crore cheque. Grow EBITDA for five years, apply the exit multiple, then repay remaining debt before calculating equity proceeds. Annual paydown is an assumed cash amount. This simplified deal has no interim dividends or surplus cash accumulation.

Practice: set the base exit multiple to 8. The entry cheque should stay ₹93 crore while exit equity and IRR fall. Explain which part of the return depended on selling at a higher multiple.
