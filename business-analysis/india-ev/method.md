# Method and worked examples

## Rebuild the Excel view
1. In Excel choose Blank workbook. Rename Sheet1 **Analysis**. Starting in A1, enter these headings from left to right: Manufacturer, FY24 share, FY25 share, Change in percentage points.
2. Copy the blue inputs from the supplied model into the same locations. Dark calculated cells are the ones to rebuild. Use Formulas → Show Formulas in the original to inspect any row.
3. Enter the following formulas. Drag the small square on the lower-right corner of the first formula down the column where indicated.

- D2: =100*(C2-B2). Fill through row 6.
4. Select the Manufacturer and Change in percentage points columns (hold Ctrl for separate ranges). Choose Insert → Column chart. Title it **Change in market share, percentage points**.

## Build the slides
Open the source report at https://evreporter.com/wp-content/uploads/2025/05/EVreporter-India-EV-Report-FY24-25.pdf and locate the FY24/FY25 OEM share comparison on pages 9–10. Copy the five displayed shares without renormalizing them. For Bajaj subtract 11.1% from 19.7%: a gain of 8.6 percentage points. This measures competitive position within high-speed electric two-wheelers. It does not measure growth in units.

Open PowerPoint → New. Put the decision question on slide 1. On slide 2 paste your Excel chart and label the biggest gain and decline. Use slide 3 to identify one follow-up question the data cannot answer. On slide 4 give the source, fiscal years, market definition and denominator. Compare with Market_brief.pptx.
