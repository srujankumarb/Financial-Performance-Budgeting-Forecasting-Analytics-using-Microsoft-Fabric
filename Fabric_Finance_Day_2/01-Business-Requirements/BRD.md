# Business requirements document

**Kaveri Home Distribution | Financial planning and analysis | Version 0.1**

Prepared by Srujan Kumar for a simulated CFO requirements meeting. The requirements and success criteria are proposed for a portfolio exercise. Review and approval remain open.

## 1. Decision and scope

At the 30 November 2026 close, the CFO needs to know which expenses and regions explain the gap between actual and planned operating profit. The finance team must estimate the year-end result and assess a specific cost-saving action.

The analysis covers the management profit and loss statement through operating profit, in INR. It excludes interest, income tax, cash flows, balance sheets and product-level profitability. The source files contain account postings rather than units or customer orders.

## 2. Stakeholders and responsibilities

| Role | Decision or responsibility |
|---|---|
| CEO and CFO | Review the overall position, year-end risk and proposed actions. |
| Finance Manager | Own the source extracts, confirm the monthly close and reconcile totals. |
| FP&A analyst | Explain the variances and maintain dated forecasts and assumptions. |
| Regional and department managers | Review spending in their permitted scope and investigate anomalies. |
| Data analyst | Build the model and reports, test refresh and record validation evidence. |

## 3. Reporting requirements

| ID | Report page | What a user must be able to do |
|---|---|---|
| R1 | Executive overview | Compare revenue, gross profit, EBITDA, operating profit and margins with budget. Identify the largest regional shortfall. |
| R2 | P&L statement | Expand totals to account lines. Compare monthly and cumulative amounts with the prior year and the available budget. |
| R3 | Budget and variance | Trace the operating profit gap to revenue, product costs, operating expenses and depreciation. Select a region to see relevant spending by centre and account. |
| R4 | Forecast and scenarios | Compare the full-year outlook with target. Test a 10% reduction in remaining West outbound freight with revenue and other costs unchanged. Show the remaining gap. |

Use fiscal year, quarter, month and region filters. Add department, centre and account filters on detailed views. Show selected periods, units, last successful refresh and latest closed month. Provide drill-down, detail navigation, explanatory tooltips, reset filters and bookmarks for common views.

Use blue for actuals, grey for budget and amber for forecast. Pair favourable and unfavourable colours with explicit labels. A department with no sales should show expense measures and a blank revenue-based margin.

## 4. Data and reporting calendar

Finance supplies [five CSV extracts](../02-Datasets/README.md). The fiscal year runs April to March. Q1 begins in April, Q2 in July, Q3 in October and Q4 in January.

- Initial close covers posted actuals from April 2024 to November 2026. The approved FY 2026-27 budget covers April 2026 to March 2027.
- Compare April to November 2026 against those same budget months and against April to November 2025 for year-over-year analysis.
- Provide month, quarter, fiscal year, QTD and YTD views. For quarterly comparisons, use complete quarters or equivalent elapsed months. MTD is conditional on a partial-month feed and an agreed comparison rule.
- A missing budget stays blank. Present forecasts for future periods separately from closed actuals. Freeze the November forecast before loading December.

## 5. Refresh and reliability

Schedule a daily source check at 6 AM IST. Aim for validated data by 8 AM IST. For the exercise, the Finance Manager supplies periodic files. A daily run with no new inputs should retain prior figures and show the latest data period. Monthly reporting is due within five working days of financial close.

Identify new or corrected postings by PostingID. Resolve conflicting updates with Finance when file order is unclear. Replace budget records only after an approved revision, preserving the prior baseline. On failed checks, keep the last valid results, log the cause and notify the designated reviewer. Reruns must preserve totals.

## 6. Access policy

| Viewer | Permitted scope |
|---|---|
| CEO, CFO and Finance Manager | All four regions |
| FP&A analyst | Approved scope for the assigned analysis |
| Regional manager | Assigned region only |
| Department manager | Assigned department only |
| Unmapped identity | No financial rows |

Control report access separately from row-level security. Use fictional identities for testing and a reviewed mapping of identities to allowed centres. Test one allowed and one denied view per role, including drill-through. Resolve overlapping assignments before granting access.

## 7. Acceptance plan

All entries below are targets. The local CSV checks support later validation. They do not establish performance of the Fabric implementation.

| ID | Target | Evidence to collect |
|---|---|---|
| A1 | 100% reconciliation | Compare every monthly P&L line in SQL and Power BI to reference amounts to the paise, before display rounding. |
| A2 | Zero duplicate posting IDs | Replay December twice and confirm 16,104 distinct postings after both runs. Test one corrected amount separately. |
| A3 | At least 50% less manual reporting time | Time the same reporting task before and after automation. Compare hands-on minutes under the same conditions. |
| A4 | Key pages load in under 5 seconds | Record elapsed times for three runs per page under documented device, network and filter conditions. Report every run. |
| A5 | Updated by 8 AM IST | Save run history for a new file, a no-change run and a simulated failure. Verify the failure warning. |
| A6 | All access cases pass | Record expected and visible centres per test identity, including an unmapped identity. |
| A7 | Finance review completed | Review the P&L, variance bridge and assumptions with the simulated Finance Manager and CFO. Keep a dated checklist of unresolved issues. |

## 8. Open decisions

Confirm how revised postings are timestamped, who approves budget versions, and how late files affect the close. Agree on a benchmark for forecast accuracy once several monthly outcomes are available. Record any simulated approvals as such.
