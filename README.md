# Why did sales beat budget while operating profit fell short?

**Microsoft Fabric financial analytics | Srujan Kumar | Independent portfolio project**

Kaveri Home Distribution is a fictional Indian distributor with four regions and 16 cost centres. Its finance team wants to understand the operating profit gap and decide whether a change in spending could help meet the March 2027 target.

**Stage** | Requirements and source data review. The Fabric build, Power BI reports and performance tests are planned. All financial records are synthetic.

## The November review

From April to November 2026, revenue exceeded budget by ₹76.08 lakh. The cost of goods sold exceeded budget by ₹78.55 lakh. The extra product cost alone more than absorbed the sales gain.

| ₹ lakh, rounded | Actual | Budget | Actual less budget |
|---|---:|---:|---:|
| Revenue | 1,738.08 | 1,662.00 | +76.08 |
| Cost of goods sold | 1,231.73 | 1,153.18 | +78.55 |
| Gross profit | 506.35 | 508.82 | −2.47 |
| Operating expenses before depreciation | 346.48 | 335.85 | +10.63 |
| Depreciation | 19.20 | 19.20 | 0.00 |
| **Operating profit** | **140.67** | **153.77** | **−13.10** |

These figures are calculated from the source CSVs. Higher operating expenses account for ₹10.63 lakh of the ₹13.10 lakh shortfall. The first investigation will compare the expense mix by region, then check which amounts rose faster than revenue. The data can identify where the gap occurred. Confirming why it occurred may require supplier prices or shipment records.

## Explore the project

- [Business requirements](01-Business-Requirements/BRD.md) cover the CFO’s decision, reporting scope and acceptance tests.
- [KPI definitions](01-Business-Requirements/KPI_Dictionary.md) explain calculations, comparison periods and signs.
- [Dataset guide](02-Datasets/README.md) identifies the five starting files and the December test.
- [Architecture](03-Architecture/README.md) describes the planned Fabric workflow and model.

## Reproduce the source checks

Download the repository and run `python 02-Datasets/checks/verify.py` from its top folder with Python 3.9 or later. The script uses only the Python standard library. It validates source keys and amounts, reconciles the management P&L, and checks that reprocessing December does not double-count records in the local simulation.

## Planned deliverables

1. Load the five starting CSVs into a Lakehouse. Use Dataflow Gen2 to prepare Warehouse staging tables.
2. Build monthly facts and shared dimensions in SQL. Reconcile totals before creating the Direct Lake semantic model.
3. Build Power BI views for executive performance, P&L, budget drivers and forecast scenarios.
4. Compare the forecast with the held-out December results. Test refresh and access rules, then document any exceptions.
5. Save report screenshots, an Import-mode portfolio copy and a walkthrough of the model before trial expiry.

Only synthetic inputs and reviewed project outputs belong here. Keep credentials, tenant details, private identity mappings and connection settings out of the repository.
