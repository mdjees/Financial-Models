# Trent Limited — DCF Model Review

## Purpose and status
This note reviews the submitted Trent Limited DCF workbook and its reported outputs. It is a model-quality review, not a current valuation or investment recommendation.

**Status: not ready to present as a final valuation.** The workbook was inspected directly, but the repository contains this review note rather than the Excel source file. No corrected valuation has been calculated.

## Model structure and reported assumptions
The workbook includes historical income statement and balance sheet links, FY2027–FY2031 revenue and FCFF projections, WACC, Gordon growth terminal value, an enterprise-to-equity bridge and a WACC / terminal-growth sensitivity table.

Key assumptions visible in the workbook include 25% starting revenue growth, 2 percentage-point annual tapering, 6.0% terminal growth, 7.05% risk-free rate and 25% tax rate. The workbook's sensitivity table centres on a WACC of approximately 11.81%. Its conclusion states an estimated value of about ₹1,338 per share against a reference price of ₹2,789; these are workbook-specific historical outputs, not current market data.

## Workbook-specific audit findings

### 1. Gross margin is incorrectly calculated
On the `DCF_Trent` sheet, row 35 calculates gross profit as revenue less COGS. However, row 36 calculates `% margin` as `COGS / Revenue` (for example, cell C36 is `=C33/C31`). The conventional gross-margin formula should be `Gross Profit / Revenue` (for example, `=C35/C31`). This is a confirmed formula issue in the supplied workbook. Recheck all historical and forecast margins after correction.

### 2. Reinvestment is a simplified proxy
The FCFF schedule calculates reinvestment as 50% of NOPAT (`row 90`). It does not separately forecast capital expenditure and change in net working capital. This is not a transparent operating reinvestment schedule and may distort free cash flow.

A more auditable FCFF bridge is:

`FCFF = EBIT × (1 - Tax Rate) + D&A - CapEx - Change in NWC`

Build explicit schedules for capex, depreciation, working capital and fixed assets.

### 3. Terminal growth requires stronger support
The terminal growth assumption is 6.0%. This is a demanding perpetual-growth assumption and must be justified against long-run nominal growth, inflation, industry maturity and the company's reinvestment needs. Test lower terminal-growth cases and ensure `g < WACC` in every scenario.

### 4. Valuation date fields are blank
The workbook's assumption labels include valuation date and projection period, but the corresponding inputs are blank. The forecast schedule labels FY2027E–FY2031E. Add the exact valuation date, fiscal-year convention and source-data cut-off.

### 5. Enterprise-to-equity bridge needs a full reconciliation
The workbook subtracts debt and adds cash / investments in its equity bridge. Reconcile all components to the latest balance sheet, including leases, non-operating assets, minority interest and diluted shares, and check for omissions or double counting.

### 6. WACC inputs need source documentation
Document the date and source for the risk-free rate, equity risk premium, beta, cost of debt, tax rate and capital structure. Confirm that beta is relevered using a consistent target debt/equity ratio and that the debt/equity weights sum to 100%.

### 7. Terminal value sensitivity is material
The model includes a sensitivity table for WACC and terminal growth. Disclose the percentage of enterprise value represented by the present value of terminal value and explain how sensitive the result is to small changes in WACC and `g`.

### 8. Financial statement integrity checks are needed
Add explicit checks for:
- Assets = liabilities + equity.
- Opening cash + net cash movement = closing cash.
- Debt roll-forward and interest expense.
- Retained earnings and shareholder distributions.
- Consistency between depreciation, capex and fixed assets.

## Recommended rebuild sequence
1. Lock the valuation date and source financial statements.
2. Correct gross margin and reconcile historical statements.
3. Build revenue, operating cost and working-capital assumptions.
4. Forecast capex, depreciation and change in NWC explicitly.
5. Recalculate FCFF and WACC from documented inputs.
6. Rebuild terminal value using a justified perpetual-growth assumption.
7. Complete the enterprise-to-equity bridge and diluted share count.
8. Add sensitivity and scenario analysis, then recheck all outputs.

## Limitations
The uploaded workbook was inspected for formula structure, but its source file and source-data pack are not included in this repository. The historical per-share value and reference price above are quoted from the workbook's conclusion and must not be interpreted as a current price target. This is educational analysis, not investment advice.