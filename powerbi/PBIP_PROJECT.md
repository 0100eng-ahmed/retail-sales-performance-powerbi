# PBIP project setup

## Included data
The downloadable PBIP archive includes `data/1- Raw Data - Business Data Set.xlsx`. It is a schema-compatible anonymized workbook: customer IDs and names are pseudonymized consistently, and manager names are replaced by role labels. Numeric sales, profit, quantity, order keys, and row-level grain are preserved.

## Latest visual redesign
The latest archive is `RetailSalesPerformance-Professional-Blue-Redesign.zip`. It contains four consolidated report pages, a native page navigator, a blue/Baby Blue theme, and slicers grouped in a right-side filter rail. The semantic model and existing DAX calculations are retained. The redesign has passed static JSON and ZIP checks; it has **not** been opened and runtime-tested in Power BI Desktop yet.

## Recommended setup
1. Extract the archive directly into `C:\BI`, producing `C:\BI\RetailSalesPerformance`.
2. Confirm the workbook exists at `C:\BI\RetailSalesPerformance\data\1- Raw Data - Business Data Set.xlsx`. It is already included; no separate copy is required.
3. Open `RetailSalesPerformance.pbip` in Power BI Desktop.
4. Select **Apply changes** if prompted, then run **Refresh**.
5. The `RetailExecutiveTheme.json` file is included. If the theme does not apply automatically, import it through View → Themes → Browse for themes.
6. Mark `DimDate[Date]` as the date column, then save.

## If the project is extracted elsewhere
Open Home → Transform data → Manage Parameters and change the single `SourceFilePath` parameter to the full path of the included workbook. All source queries share this parameter. Do not edit the six table queries individually.

The original unmodified workbook is not distributed because it contains identifiable names. The anonymized workbook is intended for portfolio demonstration and reproducible refresh.

`Ship Date` remains hidden and is not used for shipping-duration metrics because its source encoding is ambiguous.

Custom static checks have passed. A successful refresh and runtime validation in Power BI Desktop are still required; no claim of runtime validation should be made until that test succeeds.
