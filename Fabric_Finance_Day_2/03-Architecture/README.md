# Planned Microsoft Fabric architecture

```mermaid
flowchart TD
  A[Five source CSVs] --> B[Lakehouse raw files]
  B --> C[Dataflow Gen2]
  C --> D[Warehouse staging]
  D --> E{Checks pass?}
  E -->|Yes| F[SQL reporting tables]
  E -->|No| G[Log failure and alert Finance]
  F --> H[Direct Lake semantic model]
  H --> I[Power BI report]
  F --> J[Excel reconciliation]
```

A pipeline will coordinate the source check, transformation, validation and publication. The first load will use the five input files. December will test repeatable loading after the initial forecast is frozen.

## Model design

| Table | One row represents |
|---|---|
| DimMonth | One fiscal month, keyed by MonthStart |
| DimCentre | One region and department combination, keyed by CentreCode |
| DimAccount | One financial account, keyed by AccountCode |
| FactFinance | One month, centre, account and scenario, either Actual or Budget |
| FactForecast | One future month, centre, account, forecast version and scenario |

Keep actual posting detail in staging. Aggregate actuals to the monthly budget grain and append budget rows with a scenario field. A direct join of monthly targets to individual postings would repeat budget amounts. Expect 1,152 monthly actual rows and 432 budget rows initially.

Use one-to-many, single-direction relationships from each dimension to each fact. Select one forecast version at a time. Restrict access by allowed centre. Business rules are in the [KPI dictionary](../01-Business-Requirements/KPI_Dictionary.md).
