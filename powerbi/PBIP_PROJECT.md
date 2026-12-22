# Power BI Project Bundle

The native Power BI project bundle is provided separately as `RetailSalesPerformance-PBIP.zip` in this ChatGPT conversation. Extract it to a short local folder and open `RetailSalesPerformance.pbip` in Power BI Desktop.

## Included architecture
- FactSales: 9,994 order-line rows at Row ID grain.
- DimDate: continuous calendar covering complete order years.
- DimCustomer: 793 customer keys.
- DimProduct: 1,862 Product ID keys.
- DimGeography: 632 composite geography keys, enriched with regional manager.
- DimShipMode: four shipping modes.
- _Measures: explicit DAX measure home.
- Five single-direction relationships from dimensions to FactSales.
- Six report pages and 24 visuals.

## One-time source setup
The raw workbook is intentionally not committed to this public repository. In Power Query, edit the `SourceFilePath` parameter to the full path of the local `1- Raw Data - Business Data Set.xlsx`, then refresh.

## Data modeling decisions
- Postal Code is normalized to five-character text; 449 source values were four digits and require a leading zero.
- Geography relationships use a composite GeoKey. Region alone is not unique at the geography grain.
- Thirty-two Product IDs have inconsistent Product Name labels. DimProduct groups by Product ID and chooses the alphabetically first distinct label deterministically; the original line-level label remains hidden in FactSales.
- Returns are represented as an order-level Boolean flag. Returned Order Sales is gross associated sales, not a refund amount.
- Ship Date is retained as a hidden raw field. Shipping-duration metrics are intentionally excluded until the source encoding is verified.

## Required Desktop validation
1. Set SourceFilePath and refresh.
2. Mark DimDate[Date] as the date column.
3. Import RetailExecutiveTheme.json if it is not already applied.
4. Reconcile the headline measures against the independent source aggregates.
5. Test slicers, cross-filtering, drill interactions, accessibility, and mobile layout.
6. Save the PBIP project. Export PBIX only after the report opens and refreshes successfully.

Static JSON and report-field-reference checks passed. The project has not yet been opened or refreshed in Power BI Desktop, so it is not represented as a runtime-tested PBIX.
