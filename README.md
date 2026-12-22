# Retail Sales & Business Performance Analytics

An end-to-end retail business intelligence portfolio project: source profiling, exploratory analysis, business storytelling, a dimensional Power BI semantic model, DAX measures, and a redesigned four-page Power BI report.

## Included project assets

- Reproducible analysis outputs and Python scripts.
- Power BI model/report design and implementation documentation.
- A PBIP project package is distributed as a downloadable project archive.
- The PBIP archive now includes a schema-compatible **anonymized Excel workbook** in `data/1- Raw Data - Business Data Set.xlsx`; no separate workbook download/copy is required when using that archive.

> **Important:** The original workbook contains identifiable customer and manager names. The included sample workbook pseudonymizes customer names and IDs and replaces manager names with role labels. Order-line facts and numeric measures are preserved.

## Business questions

1. Is revenue growth accompanied by profit growth?
2. Which categories, sub-categories, regions, and states create or destroy profit?
3. How does discount depth relate to profitability?
4. Which customer segments and shipping modes contribute most?
5. How prevalent are returned orders, and what is their associated order value?
6. What decisions should leadership prioritize?

## Source data profile

| Sheet | Rows | Columns | Grain |
|---|---:|---:|---|
| Orders | 9,994 | 20 | One order line; Row ID is unique |
| Return | 296 | 2 | Returned order IDs |
| People | 4 | 2 | Regional manager mapping |

Coverage: 2014-01-03 through 2017-12-30.

## First-pass findings

| KPI | Result |
|---|---:|
| Sales | $2,297,200.86 |
| Profit | $286,397.02 |
| Profit margin | 12.47% |
| Quantity | 37,873 |
| Distinct orders | 5,009 |
| Distinct customers | 793 |
| Distinct products | 1,862 |
| Returned orders | 296 (5.91% of orders) |

Selected findings:
- Sales rose 20.36% in 2017 versus 2016, while profit rose 14.24%.
- Furniture generated $741,999.80 in sales but only $18,451.27 in profit (~2.49% margin).
- Technology and Office Supplies margins were approximately 17.39% and 17.03%.
- Tables lost $17,725.48; Bookcases lost $3,472.56; Supplies lost $1,189.10.
- Texas generated $170,188.05 in sales but lost $25,729.36.
- High-discount rows show negative aggregate profit; this is descriptive association, not proof of causation.
- Ship Date has inconsistent integer-like encodings and is excluded from shipping-duration metrics until verified.

## Repository map

```text
analysis/          Aggregate CSV outputs
documentation/     Business story, data dictionary, quality and model notes
powerbi/           DAX catalogue, report blueprint, PBIP setup guide
scripts/           Reproducible analysis and validation scripts
```

## Reproducibility

Requirements: Python 3.10+, pandas, openpyxl.

```bash
pip install -r requirements.txt
python scripts/analyze_retail.py "path/to/1- Raw Data - Business Data Set.xlsx"
python scripts/validate_project.py
```

The analysis script reads the workbook and writes aggregate CSV outputs. It does not modify the source workbook.

## Redesigned report experience

The latest PBIP archive consolidates the report into four focused pages: **Executive Overview**, **Sales & Product Intelligence**, **Market & Customer Intelligence**, and **Returns & Fulfillment**. It uses an Arctic Blue / Baby Blue theme, a wider 16:9 canvas, a native page navigator, and right-side slicer rails where relevant. The report keeps the existing semantic model and measure definitions; one redundant annual table visual was removed to reduce clutter.

## Power BI project setup

See [PBIP project setup](powerbi/PBIP_PROJECT.md). The downloadable PBIP archive includes its anonymized workbook under the `data` directory. The shared `SourceFilePath` parameter defaults to:

`C:\\BI\\RetailSalesPerformance\\data\\1- Raw Data - Business Data Set.xlsx`

Extract the archive into `C:\\BI` to use the default path. If extracting elsewhere, update the one shared parameter in Power Query → Manage Parameters; all source queries use that parameter.

## Data privacy

Do not publish the original workbook with identifiable names. Use the anonymized workbook distributed with the PBIP archive for portfolio demonstrations. The anonymized copy preserves customer grouping through stable pseudonymous IDs and preserves all numeric sales/profit/quantity values.

## Validation status

- [x] Workbook sheets, schema, row counts, and core numeric totals inspected
- [x] Customer names/IDs and manager names pseudonymized in the distributed sample workbook
- [x] Order-return key coverage checked
- [x] First-pass business summaries generated
- [x] Custom structural, TMDL-reference, and report-field checks passed
- [ ] Microsoft Power BI Desktop refresh completed successfully on the recipient machine
- [ ] DAX measures reconciled in the Power BI engine
- [ ] Report interactions, accessibility, and mobile layout tested in Desktop
- [ ] Final PBIX exported and runtime-validated

Static validation is not a substitute for a successful Power BI Desktop refresh and runtime testing.
