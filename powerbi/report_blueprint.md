# Power BI Report Blueprint

## Design
Modern executive design; 16:9 desktop canvas and separately composed mobile layout; consistent typography, spacing, alignment and accessible contrast. Use a restrained palette, red for negative performance and teal/green for positive performance. Avoid chartjunk, 3D and misleading axes. Titles should state the analytical message.

## Pages
1. Executive Overview — Sales, Profit, Margin, Orders, Customers, Returned Order Rate; monthly sales/profit; category contribution; region comparison; insight callout.
2. Sales & Profit Trends — monthly trends, YoY growth, year/month matrix, margin trend.
3. Product & Discount Performance — category/sub-category sales vs profit, product ranking, discount vs margin, loss-making items.
4. Regional Performance — state/region profit, regional category mix, top/bottom states; map only if geography is verified and adds value.
5. Customer & Segment Analysis — segment contribution, customer ranking, order frequency/value; do not label churn/loyalty without defined rules.
6. Returns & Fulfillment — returned-order count/rate and associated order value (not refunds), ship mode mix. Shipping duration omitted until Ship Date is fixed.

## QA
Use synchronized slicers only when useful; preserve filter context in drill-through; use tooltips for secondary context. Test keyboard navigation, alt text, contrast, mobile layout, cross-filter behavior, and visual performance. Reconcile KPI values with independent source aggregates.
