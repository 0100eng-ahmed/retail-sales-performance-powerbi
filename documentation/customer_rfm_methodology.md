# Customer RFM Analysis

## Method
Customer-level metrics were calculated from the order-line table:
- Recency: days between the customer's latest Order Date and the day after the dataset's latest Order Date (2017-12-31).
- Frequency: distinct Order IDs.
- Monetary: sum of Sales.

Each R, F and M dimension was scored into quintiles using percentile bins over the rank of each value (`rank(method='first')`) so ties are assigned deterministically. Recency is reverse-scored (lower recency = higher score); frequency and monetary are forward-scored. Recency is reverse-scored (more recent = higher score); frequency and monetary are forward-scored. Segments are heuristic labels:
- Champions: R>=4, F>=4, M>=4
- Loyal / Active: R>=3 and F>=3, excluding Champions
- Recent Customers: R>=4 and F<=2, excluding earlier groups
- At Risk: R<=2 and F>=3, excluding earlier groups
- Needs Attention: remaining customers

## Results
| Segment | Customers | Average recency days | Average orders | Average sales/customer | Total sales |
|---|---:|---:|---:|---:|---:|
| At Risk | 146 | 220.2 | 7.49 | $3,407.51 | $497,495.99 |
| Champions | 106 | 25.5 | 9.31 | $5,287.72 | $560,498.82 |
| Loyal / Active | 224 | 49.9 | 7.57 | $2,900.09 | $649,620.94 |
| Needs Attention | 229 | 300.7 | 3.79 | $1,878.58 | $430,195.68 |
| Recent Customers | 88 | 26.2 | 4.15 | $1,811.24 | $159,389.43 |

## Interpretation and caveats
The largest segment is Needs Attention (229 customers), while Champions contribute $560.5K sales. At Risk customers represent 146 accounts and $497.5K sales, warranting a retention review. These labels are rule-based analytical groupings, not validated churn predictions. The dataset ends in 2017, so recency is historical relative to 2017-12-31 and must not be presented as current customer status. Monetary is gross recorded sales, not lifetime value or net revenue.
