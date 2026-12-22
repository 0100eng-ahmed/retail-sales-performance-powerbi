# Power BI Semantic Model Design

## Fact grain
- FactSales: one row per source order line; Row ID is unique.
- Return: one row per returned order ID. It is an order-level flag, not a refund fact.

## Proposed dimensions
- DimDate: continuous 2014-01-01 through 2017-12-31; active relationship to FactSales[Order Date].
- DimOrder: one row per Order ID; include returned flag after left-joining Return.
- DimCustomer: one row per Customer ID.
- DimProduct: one row per Product ID with product name/category/sub-category.
- DimGeography: distinct Location, State, Postal Code, Region. Confirm whether Location means city.
- DimRegionManager: People sheet, one row per Region.

## Relationship guidance
Use one-to-many, single-direction relationships from dimensions to FactSales. Avoid unnecessary bidirectional filtering. Merge the returned flag into DimOrder and relate DimOrder (one) to FactSales (many); avoid a second active filter path through a separate return fact. Merge regional manager into geography if that avoids ambiguous paths.

## Quality gates
- Row ID unique; Order ID repeats by design at line grain.
- Every Return[Order ID] matches Orders.
- People[Region] is unique and covers all sales regions.
- Ship Date is malformed/ambiguous and must not be used for duration calculations.
- Consider Postal Code as text to preserve leading zeros.

Use explicit measures, hide technical keys, mark the date table, document measures, use display folders and format strings, and reconcile headline measures to independent source aggregates.


## Implemented model details
The PBIP project includes FactSales, DimDate, DimCustomer, DimProduct, DimGeography, DimShipMode, and _Measures. Five single-direction dimension-to-fact relationships are defined. Returns are merged into FactSales as an order-level Boolean flag to avoid a second ambiguous filter path.

Postal codes are normalized to five-character text in Power Query. Product dimension rows are grouped by Product ID; 32 conflicting product labels are resolved with a deterministic alphabetical-first rule and disclosed in the data-quality report.

The Date dimension is generated as a continuous Power Query table from January 1 of the first order year through December 31 of the last order year. After opening the project, mark DimDate[Date] as the date column in Desktop.
