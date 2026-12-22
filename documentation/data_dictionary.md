# Source Data Dictionary

## Orders — 9,994 rows, 20 columns
| Field | Source type | Description / modeling note |
|---|---|---|
| Row ID | Integer | Unique order-line identifier |
| Order ID | Text | Order identifier; repeats across lines |
| Order Date | Date | Valid order placement date |
| Ship Date | Integer-like | Ambiguous malformed value; do not use for date arithmetic |
| Ship Mode | Text | Shipping service level |
| Customer ID | Text | Customer key |
| Customer Name | Text | Customer display name; keep out of public raw extracts |
| Segment | Text | Customer segment |
| Location | Text | Locality field; confirm whether it represents city |
| State | Text | State/province |
| Postal Code | Integer | Consider text type to preserve leading zeros |
| Region | Text | Sales region |
| Product ID | Text | Product key |
| Category | Text | Product category |
| Sub-Category | Text | Product sub-category |
| Product Name | Text | Product display name |
| Sales | Decimal | Sales amount; confirm currency metadata |
| Quantity | Integer | Units on order line |
| Discount | Decimal | Rate; observed 0.00–0.80 |
| Profit | Decimal | Profit amount |

## Return — 296 rows, 2 columns
- Returned: text return indicator (observed Yes).
- Order ID: returned order identifier; order-level grain.

## People — 4 rows, 2 columns
- Person: regional manager/person name.
- Region: assigned region.

Types reflect the uploaded workbook as read by Python/openpyxl. Confirm business definitions and currency metadata with the data owner.
