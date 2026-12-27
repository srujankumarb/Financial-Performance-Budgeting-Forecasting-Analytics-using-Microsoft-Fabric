# Synthetic data guide

For the first load, copy only the five CSV files from [input](input) into the raw files folder of the finance Lakehouse. Preserve the originals. Use text for identifiers, dates for ISO dates and fixed decimals for rupee amounts.

| File | Rows | Grain and key |
|---|---:|---|
| [actuals.csv](input/actuals.csv) | 15,616 | One P&L posting per PostingID. Derive MonthStart from PostingDate. |
| [budget.csv](input/budget.csv) | 432 | One monthly budget per MonthStart, CentreCode and AccountCode. |
| [accounts.csv](input/accounts.csv) | 9 | AccountCode determines account label, P&L group and profit sign. |
| [cost_centres.csv](input/cost_centres.csv) | 16 | CentreCode determines region, hub and department. |
| [months.csv](input/months.csv) | 36 | MonthStart determines fiscal year, quarter, month number and display name. |

## Keep these out of the initial model

- [December postings](refresh_only/december_2026.csv) contain 488 additional records. Use them only after recording the November forecast.
- [Control totals](checks/control_totals.csv) contain reference figures. The final two rows repeat April to November totals for reconciliation. Never add them to the monthly rows.
- [Source verification](checks/verify.py) checks the original files separately from the future Fabric implementation. It does not write to them.
