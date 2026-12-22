# Business Story: Growth Is Not the Same as Healthy Growth

## Executive narrative
Across 5,009 orders from 2014-01-03 to 2017-12-30, the business recorded $2.297M sales, $286.4K profit, and a 12.47% profit margin. In 2017, sales grew 20.36% year over year, while profit grew 14.24%. Revenue growth is outpacing profit growth; leadership should investigate margin quality rather than celebrate revenue alone.

## Evidence
### Sales growth vs profit growth
2016 sales were $609.2K and profit $81.8K. In 2017, sales reached $733.2K and profit $93.4K. Sales growth was 20.36%, profit growth 14.24%.

### Furniture is high-revenue, low-margin
Furniture generated $742.0K sales and $18.5K profit, a 2.49% margin. Technology margin was 17.40%; Office Supplies was 17.04%.

### Loss-making sub-categories
- Tables: -$17,725.48 profit on $206,965.53 sales (-8.56% margin).
- Bookcases: -$3,472.56 on $114,880.00 (-3.02%).
- Supplies: -$1,189.10 on $46,673.54 (-2.55%).

### Geographic performance
West margin: 14.94%; East: 13.48%; South: 11.93%; Central: 7.92%. Texas produced $170,188.05 sales and -$25,729.36 profit (-15.12% margin).

### Discounts
Observed discounts range from 0% to 80%. Each observed discount level at 30% and above has negative aggregate profit. This is descriptive association, not causal proof; product mix and exceptional promotions may contribute.

### Returns
There are 296 returned orders (5.91%). Those orders are associated with $180.5K line sales and $23.2K line profit in the source. The Return sheet has no refund value, returned quantity, return date, reason, or line-level allocation. Do not subtract all sales of a returned order from net sales.

## Leadership recommendations
1. Review margin alongside revenue in commercial performance reviews.
2. Run a Furniture deep dive, beginning with Tables and Bookcases.
3. Audit transactions with discounts of 30%+ and define approval controls using contribution margin.
4. Investigate Texas and Central region performance by product mix and discount behavior.
5. Improve returns data capture: returned lines, quantities, refund values, reasons, and dates.
6. Verify Ship Date source encoding before publishing delivery-time KPIs.

## Power BI storytelling sequence
1. The headline: $2.30M sales, $286.4K profit, 12.47% margin.
2. The tension: 2017 sales growth exceeded profit growth.
3. Where value is created: Technology and Office Supplies.
4. Where value leaks: Furniture, loss-making sub-categories, deep-discount records, Texas and Central.
5. What to do: margin recovery, discount governance, and better return/fulfillment data.

## Limitations
Four-year historical dataset; Ship Date is not a valid parsed date; returns are order-level flags, not refund transactions; findings are descriptive, not causal; confirm currency metadata before external publication.


### 7. Customer value is concentrated across distinct RFM groups
A historical RFM segmentation (relative to 2017-12-30) identifies 106 Champions with $560.5K recorded sales, 224 Loyal / Active customers with $649.6K, and 146 At Risk customers with $497.5K. The largest group is Needs Attention (229 customers). These are heuristic quintile-based groups, not churn predictions or current customer status. See customer_rfm_methodology.md.
