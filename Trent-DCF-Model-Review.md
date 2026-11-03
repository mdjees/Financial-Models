# Trent Limited — DCF Model Review

## Purpose and status
This note reviews the assumptions and outputs reported in the accompanying Trent Limited DCF exercise. It is a model-quality review, not a current valuation or investment recommendation.

**Status: review required before publication as a completed valuation model.** The source Excel workbook is not included in this repository, so formulas cannot be independently recalculated here.

## Reported model inputs and outputs
The PDF reports:
- Forecast years: FY2027–FY2031.
- Revenue growth assumption: 25%, with annual tapering of 2%.
- Risk-free rate: approximately 7.05%.
- Equity risk premium: approximately 4.95%.
- Levered beta: 1.12.
- Cost of equity: approximately 12.6%.
- WACC: 11.81%.
- Terminal growth: 6.00%.
- Terminal-year FCFF: approximately ₹5,713 crore.
- Terminal value: approximately ₹1,04,204 crore.
- Reported implied value: approximately ₹1,338 per share; reference price in the report: ₹2,789.

These are historical outputs copied from the submitted exercise. They must not be interpreted as current market data.

## Material issues to resolve

### 1. Gross margin formula
The workbook review identified a gross-margin formula using cost of goods sold divided by revenue. The conventional gross-margin formula is:

`Gross Margin = (Revenue - COGS) / Revenue`

Recheck all downstream margins and valuation outputs after correcting the formula.

### 2. Reinvestment proxy
The model uses a 50% NOPAT reinvestment proxy rather than separately forecasting capital expenditure and change in net working capital. For a more auditable FCFF model, build explicit schedules for:
- Capital expenditure.
- Depreciation and amortisation.
- Change in net working capital.
- Reinvestment rate and return implications.

A standard FCFF bridge is:

`FCFF = EBIT × (1 - Tax Rate) + D&A - CapEx - Change in NWC`

### 3. Terminal growth assumption
The 6.0% terminal growth assumption is high relative to a mature perpetual-growth framework and must be explicitly justified. Test a range of lower terminal growth rates and ensure terminal growth remains below WACC.

### 4. Terminal value concentration
The reported present value of terminal value is approximately ₹59,627 crore. Compare it with total enterprise value and disclose the percentage of value attributable to the terminal period. A high concentration makes the valuation particularly sensitive to WACC and terminal growth.

### 5. Valuation date and forecast period
The PDF leaves valuation date and projection-period fields blank while showing FY2027–FY2031 forecasts. Add the exact valuation date, fiscal-year convention, and source-data cut-off.

### 6. Enterprise-to-equity bridge
Reconcile enterprise value to equity value using cash, debt, leases, non-operating investments, minority interest, and any other relevant claims/assets. Confirm that investments are not omitted or double-counted.

### 7. Balance-sheet and cash-flow integrity
Add checks for:
- Balance sheet: assets = liabilities + equity.
- Cash movement: opening cash + net change = closing cash.
- Debt roll-forward and interest expense.
- Retained earnings and shareholder distributions.
- Consistency between depreciation, capex, and fixed assets.

## Recommended rebuild sequence
1. Lock the valuation date and source financial statements.
2. Correct historical gross margin and reconcile the historical statements.
3. Build operating assumptions and forecast schedules.
4. Calculate FCFF from EBIT, tax, D&A, capex, and working capital.
5. Rebuild WACC from sourced market inputs and target capital structure.
6. Recalculate terminal value using justified perpetual growth.
7. Complete the enterprise-to-equity bridge and diluted share count.
8. Add WACC/terminal-growth sensitivity and scenario analysis.
9. Recheck all outputs and document source dates.

## Limitations
This review is based on the submitted PDF and the previously identified workbook formula issues. Without the underlying Excel workbook and source data, this note cannot certify formula integrity or produce a corrected fair value. No reported per-share value in this note is a current price target.
