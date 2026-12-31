# Power BI build instructions
1. Run `python -m src.pipeline`.
2. In Power BI Desktop, Get Data > Text/CSV > `data/processed/incident_mart.csv`.
3. Set `opened_at` and `resolved_at` to Date/Time, `resolution_hours` to Decimal, and `sla_breached` to True/False.
4. Create measures (rename imported table to `incident_mart`):
```dax
Total Incidents = COUNTROWS(incident_mart)
MTTR Hours = AVERAGE(incident_mart[resolution_hours])
SLA Compliance % = DIVIDE(CALCULATE(COUNTROWS(incident_mart), incident_mart[sla_breached] = FALSE()), [Total Incidents])
Change-Window Incidents = CALCULATE(COUNTROWS(incident_mart), NOT(ISBLANK(incident_mart[change_id])))
```
5. Build cards for the four measures, a line chart with `opened_at` by month and incident count, bars by service and priority, and slicers for region and environment.
6. Screenshots in `dashboard/mockups` are **illustrative Python-rendered mockups, not Power BI screenshots**. No PBIX is included.
