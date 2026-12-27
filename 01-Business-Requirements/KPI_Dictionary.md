# Financial KPI dictionary

Amounts are in INR. Store costs as positive amounts. Apply the profit sign once when summing contributions. Format ratios as percentages and show N/A when the base is missing or zero. Recalculate each total margin from the totals.

| Measure | Definition |
|---|---|
| Revenue | Sum of product sales, account 4000. |
| Revenue growth | (Current sales − comparable prior sales) ÷ comparable prior sales. Label MoM, QoQ or YoY. |
| YTD revenue | Sales from 1 April through the selected closed month in that fiscal year. |
| COGS | Cost of products sold, account 5000. |
| Gross profit | Revenue − COGS. |
| OpEx | Accounts 6010 through 6060, covering payroll, promotions, freight, rent and office costs. |
| Department spend | Sum of expenses by department and centre. Display the expense category being measured. |
| EBITDA | Gross profit − OpEx, before depreciation and amortisation. |
| Operating profit (EBIT) | EBITDA − depreciation (6100). Amortisation is zero in this case. |
| Gross, EBITDA and operating margins | The relevant profit ÷ revenue. Compare two margins in percentage points. |
| Cost ratios | COGS ÷ revenue or OpEx ÷ revenue, in the same scope. |
| Approved budget | Sum the approved budget for matching fiscal months, centres and accounts. |
| Revenue or expense variance | Actual − budget. Divide by positive budget for the relative variance. |
| Spending utilisation | Actual spending ÷ approved spending for the selected scope and period. |
| Profit impact | (Actual − budget) × ProfitSign by account. Positive helps profit, negative hurts it. |
| Full-year revenue and EBIT forecast | Combine closed actuals and open-month estimates in one dated forecast version, then calculate the P&L. |
| Forecast gap | Full-year forecast − annual budget. Divide by annual budget for percentage gap. |
| Forecast accuracy | For positive actual revenue, 1 − absolute forecast error ÷ actual revenue. Compare the earlier version with the same month’s outcome. This measure may be negative. |
| Required savings | Greater of zero and target EBIT less expected EBIT, assuming fixed revenue and other costs. |
| EBITDA target scenario | Target EBITDA = revenue × target margin. Maximum OpEx = gross profit − target EBITDA. A negative ceiling means OpEx cuts alone cannot achieve the target. |

## Forecast assumptions

For each centre and account, scale December to March budget by the ratio of September to November actual totals to budget totals. If that base is missing or zero, use the future budget and flag the fallback. Flag missing future budgets for review. Consider whether one-off spending should continue.

Use West freight (6030) as a separate sensitivity test. Reduce only unclosed months by 10% in the scenario. Keep the baseline intact and label the result hypothetical.

## Checks to explain in an interview

- ₹190 lakh forecast against ₹200 lakh budget gives −₹10 lakh, a 5% shortfall and 95% achievement.
- An EBITDA margin of 16% against 20% planned is a 4 percentage point decline.
- A rise in costs can accompany sales growth. Check the relevant cost ratio and ask for volume and price data before assigning a cause.
