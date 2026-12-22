# Power BI Report Blueprint

## Visual direction
Arctic Blue / Baby Blue executive identity, light blue canvas, white visual surfaces, navy typography, restrained blue data colors, and consistent spacing. Use a wide 16:9 desktop canvas. Keep chart titles analytical and understandable; use the right-side rail for page-level slicers. Use the native page navigator at the top for in-report navigation. Avoid decorative chart clutter and unexplained metric labels.

## Consolidated pages
1. **Executive Overview** — core KPI card, monthly sales/profit trend, category contribution, regional margin, Region and Year slicers.
2. **Sales & Product Intelligence** — sales and profit trends, category profitability, discount/profit relationship, loss-making sub-categories, Product and Year slicers.
3. **Market & Customer Intelligence** — region sales/profit, state performance, customer KPIs, segment contribution, customer table, Manager and State slicers.
4. **Returns & Fulfillment** — returned-order KPIs, shipping-mode sales and margin, Year slicer. Returned-order sales are associated order value, not refund value.

## Navigation and filters
The report uses a native Power BI page navigator inside each page rather than relying only on bottom page tabs. Slicers are positioned together in a consistent right-side filter rail. Validate navigator behavior, slicer interactions, and page-level filter context in Power BI Desktop after opening the PBIP.

## QA
Preserve the semantic model and DAX definitions. Reconcile KPI values with independent source aggregates. Test page navigation, slicer interactions, cross-filter behavior, keyboard navigation, alt text, contrast, mobile layout, and visual performance. Static JSON/ZIP validation does not establish that Power BI Desktop can load, refresh, or render the report without runtime issues.