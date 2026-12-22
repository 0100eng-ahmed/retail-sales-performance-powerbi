# Retail Sales & Business Performance Analytics

An end-to-end Business Intelligence project based on a retail order-line workbook. Includes source profiling, exploratory analysis, business storytelling, semantic-model design, DAX specifications, and a native Power BI Desktop report target.

> Status: Source profiling and first-pass analysis are complete. The PBIP/TMDL/PBIR model and six-page report have been generated and statically validated. Power BI Desktop refresh/runtime validation is still pending; no tested PBIX is claimed yet.

## Business scenario
Leadership sees revenue growth but needs to know whether it is healthy growth: where profit is created or lost, how discount depth relates to margin, which products and regions need attention, and what the returns data actually supports.

## Source workbook
| Sheet | Rows | Columns | Grain |
|---|---:|---:|---|
| Orders | 9,994 | 20 | One row per order line; Row ID unique |
| Return | 296 | 2 | Returned order IDs |
| People | 4 | 2 | Regional manager mapping |

Order dates: 2014-01-03 through 2017-12-30. Raw workbook is excluded because it contains customer names and identifiers.

## First-pass results
| KPI | Result |
|---|---:|
| Sales | $2,297,200.86 |
| Profit | $286,397.02 |
| Profit margin | 12.47% |
| Quantity | 37,873 |
| Orders | 5,009 |
| Customers | 793 |
| Products | 1,862 |
| Returned orders | 296 (5.91%) |

### Findings
- 2017 sales grew 20.36% vs 2016, while profit grew 14.24%.
- Furniture produced $742.0K sales but only $18.5K profit (2.49% margin).
- Tables (-$17.7K), Bookcases (-$3.5K), and Supplies (-$1.2K) recorded aggregate losses.
- Texas produced $170.2K sales and -$25.7K profit; Central had the lowest regional margin (7.92%).
- Discount levels of 30% and above are associated with negative aggregate profit. This is descriptive, not proof of causation.
- Ship Date is malformed/ambiguous integer-like data; shipping-duration metrics are withheld until encoding is verified.
- Return flags are order-level. Associated order sales are not refund values and must not be deducted as net sales.

See documentation/business_story.md, documentation/customer_rfm_methodology.md, documentation/data_quality_report.json, documentation/data_dictionary.md, and documentation/powerbi_model_design.md.

### Customer RFM analysis
A historical, quintile-based RFM segmentation was calculated for all 793 customers. The largest group is Needs Attention (229 customers); Champions (106 customers) account for $560.5K in recorded sales. Segment labels are heuristic, relative to the dataset end date (2017-12-30), and are not churn predictions.

## Structure
- analysis/: aggregate CSV outputs
- documentation/: data dictionary, quality review, narrative, model design
- powerbi/: DAX catalogue, report blueprint, theme
- scripts/: reproducible analysis script

## Reproduce
Python 3.10+, pandas, openpyxl:

    pip install -r requirements.txt
    python scripts/analyze_retail.py "path/to/1- Raw Data - Business Data Set.xlsx"

The script reads the source and writes aggregate outputs without modifying the workbook.

## Power BI project
A native PBIP/TMDL/PBIR project bundle has been generated for this analysis and is provided as `RetailSalesPerformance-PBIP.zip` with this project delivery. It contains a seven-table semantic model, five single-direction relationships, explicit DAX measures, six report pages, and 24 visuals.

Extract the ZIP directly into `C:\BI` so the folder becomes `C:\BI\RetailSalesPerformance`. Copy the original workbook into `C:\BI\RetailSalesPerformance\data\` without renaming it. The `SourceFilePath` parameter is preconfigured for this layout. Open `RetailSalesPerformance.pbip` in Power BI Desktop, refresh, mark `DimDate[Date]` as the date column, and import `RetailExecutiveTheme.json` if needed.

The bundle passed static JSON and visual-field reference checks. It has not yet been opened or refreshed in Power BI Desktop, so it is not represented as a runtime-tested PBIX. See `powerbi/PBIP_PROJECT.md` for details.

## Privacy
Do not commit the raw workbook or customer-level extracts. Publish aggregate outputs only unless licensing and privacy requirements are cleared.

## Validation
- [x] Workbook sheets, schema, row counts and types inspected
- [x] Duplicate and null checks completed
- [x] Return keys matched to Orders
- [x] First-pass aggregate analysis exported
- [ ] Confirm business definitions and Ship Date encoding
- [x] PBIP/TMDL/PBIR project authored and statically validated
- [ ] Set local source workbook and refresh in Power BI Desktop
- [ ] Reconcile DAX measures to source calculations in Desktop
- [ ] Test filters, drill-through, accessibility and mobile layout in Desktop
- [ ] Open and validate final PBIX in Desktop
