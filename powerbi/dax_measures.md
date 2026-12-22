# DAX Measure Catalogue

Create explicit measures in a dedicated Measures table. Reconcile each result against source-level calculations before publishing.

```dax
Total Sales = SUM ( FactSales[Sales] )
Total Profit = SUM ( FactSales[Profit] )
Total Quantity = SUM ( FactSales[Quantity] )
Order Count = DISTINCTCOUNT ( FactSales[Order ID] )
Customer Count = DISTINCTCOUNT ( FactSales[Customer ID] )
Product Count = DISTINCTCOUNT ( FactSales[Product ID] )
Profit Margin % = DIVIDE ( [Total Profit], [Total Sales] )
Average Order Value = DIVIDE ( [Total Sales], [Order Count] )
Profit per Order = DIVIDE ( [Total Profit], [Order Count] )
Loss-Making Sales Lines = CALCULATE ( COUNTROWS ( FactSales ), FactSales[Profit] < 0 )
Returned Orders = CALCULATE ( DISTINCTCOUNT ( DimOrder[Order ID] ), DimOrder[Is Returned] = TRUE () )
Returned Order Rate % = DIVIDE ( [Returned Orders], [Order Count] )
Sales LY = CALCULATE ( [Total Sales], DATEADD ( DimDate[Date], -1, YEAR ) )
Sales YoY % = DIVIDE ( [Total Sales] - [Sales LY], [Sales LY] )
Profit LY = CALCULATE ( [Total Profit], DATEADD ( DimDate[Date], -1, YEAR ) )
Profit YoY % = DIVIDE ( [Total Profit] - [Profit LY], [Profit LY] )
Sales YTD = TOTALYTD ( [Total Sales], DimDate[Date] )
Profit YTD = TOTALYTD ( [Total Profit], DimDate[Date] )
```

Caveats: Returned Orders assumes a Boolean returned flag in DimOrder. Do not subtract all sales on returned orders to calculate Net Sales; refund values and returned-line allocation are absent. Do not create shipping-days measures until Ship Date is repaired. Time intelligence requires a continuous marked DimDate and active Order Date relationship.
