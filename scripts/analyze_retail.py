#!/usr/bin/env python3
"""Reproducible aggregate analysis for the retail BI project.

Usage: python scripts/analyze_retail.py path/to/workbook.xlsx --output .
Outputs only aggregate CSVs under analysis/ and a quality report under documentation/.
"""
from pathlib import Path
import argparse
import json
import numpy as np
import pandas as pd

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("workbook")
    parser.add_argument("--output", default=".")
    args = parser.parse_args()
    root = Path(args.output)
    out = root / "analysis"
    docs = root / "documentation"
    out.mkdir(parents=True, exist_ok=True)
    docs.mkdir(parents=True, exist_ok=True)

    orders = pd.read_excel(args.workbook, sheet_name="Orders")
    returns = pd.read_excel(args.workbook, sheet_name="Return")
    people = pd.read_excel(args.workbook, sheet_name="People")
    required = {"Row ID","Order ID","Order Date","Ship Date","Ship Mode","Customer ID",
                "Customer Name","Segment","Location","State","Postal Code","Region",
                "Product ID","Category","Sub-Category","Product Name","Sales","Quantity",
                "Discount","Profit"}
    missing = required - set(orders.columns)
    if missing:
        raise ValueError(f"Orders is missing required columns: {sorted(missing)}")
    orders["Order Date"] = pd.to_datetime(orders["Order Date"], errors="coerce")
    if orders["Order Date"].isna().any():
        raise ValueError("Order Date contains values that could not be parsed.")
    returned_ids = set(returns["Order ID"].dropna().astype(str))
    orders["Is Returned"] = orders["Order ID"].astype(str).isin(returned_ids)
    orders["Order Year"] = orders["Order Date"].dt.year
    orders["Order Month"] = orders["Order Date"].dt.to_period("M").astype(str)

    def aggregate(dimensions, filename):
        result = orders.groupby(dimensions, dropna=False).agg(
            Orders=("Order ID","nunique"), Sales=("Sales","sum"),
            Profit=("Profit","sum"), Quantity=("Quantity","sum")
        ).reset_index()
        result["Profit_Margin"] = result["Profit"] / result["Sales"]
        result.to_csv(out / filename, index=False)

    for dim, filename in [
        ("Category","sales_by_category.csv"),("Sub-Category","sales_by_subcategory.csv"),
        ("Region","sales_by_region.csv"),("Segment","sales_by_segment.csv"),
        ("Ship Mode","sales_by_ship_mode.csv"),("State","sales_by_state.csv")
    ]:
        aggregate([dim], filename)

    annual = orders.groupby("Order Year").agg(
        Sales=("Sales","sum"), Profit=("Profit","sum"),
        Orders=("Order ID","nunique"), Quantity=("Quantity","sum")
    ).reset_index()
    annual["Sales_YoY_Pct"] = annual["Sales"].pct_change()
    annual["Profit_YoY_Pct"] = annual["Profit"].pct_change()
    annual.to_csv(out / "annual_performance.csv", index=False)

    monthly = orders.groupby("Order Month").agg(
        Sales=("Sales","sum"), Profit=("Profit","sum"),
        Orders=("Order ID","nunique"), Quantity=("Quantity","sum")
    ).reset_index()
    monthly.to_csv(out / "monthly_performance.csv", index=False)

    discount = orders.groupby("Discount").agg(
        Lines=("Row ID","count"), Sales=("Sales","sum"), Profit=("Profit","sum")
    ).reset_index()
    discount["Profit_Margin"] = discount["Profit"] / discount["Sales"]
    discount.to_csv(out / "discount_performance.csv", index=False)

    returned = orders.groupby("Is Returned").agg(
        Lines=("Row ID","count"), Orders=("Order ID","nunique"),
        Sales=("Sales","sum"), Profit=("Profit","sum")
    ).reset_index()
    returned.to_csv(out / "return_status_summary.csv", index=False)

    reference_date = orders["Order Date"].max() + pd.Timedelta(days=1)
    customers = orders.groupby(["Customer ID","Customer Name","Segment"]).agg(
        Last_Order_Date=("Order Date","max"), Frequency=("Order ID","nunique"),
        Monetary=("Sales","sum")
    ).reset_index()
    customers["Recency"] = (reference_date - customers["Last_Order_Date"]).dt.days
    customers["RScore"] = pd.qcut(customers["Recency"].rank(method="first"),5,labels=[5,4,3,2,1]).astype(int)
    customers["FScore"] = pd.qcut(customers["Frequency"].rank(method="first"),5,labels=[1,2,3,4,5]).astype(int)
    customers["MScore"] = pd.qcut(customers["Monetary"].rank(method="first"),5,labels=[1,2,3,4,5]).astype(int)
    customers["RFM Segment"] = np.select([
        (customers.RScore>=4)&(customers.FScore>=4)&(customers.MScore>=4),
        (customers.RScore>=3)&(customers.FScore>=3),
        (customers.RScore>=4)&(customers.FScore<=2),
        (customers.RScore<=2)&(customers.FScore>=3)
    ],["Champions","Loyal / Active","Recent Customers","At Risk"],default="Needs Attention")
    rfm = customers.groupby("RFM Segment").agg(
        Customers=("Customer ID","nunique"), Avg_Recency_Days=("Recency","mean"),
        Avg_Orders=("Frequency","mean"), Avg_Sales=("Monetary","mean"),
        Total_Sales=("Monetary","sum")
    ).reset_index()
    rfm.to_csv(out / "rfm_segment_summary.csv", index=False)

    postal_lengths = {str(k):int(v) for k,v in orders["Postal Code"].astype(str).str.len().value_counts().sort_index().items()}
    quality = {
        "source_file": Path(args.workbook).name,
        "sheets": {"Orders":{"rows":len(orders),"columns":20},"Return":{"rows":len(returns),"columns":len(returns.columns)},"People":{"rows":len(people),"columns":len(people.columns)}},
        "orders": {
            "row_id_duplicates":int(orders["Row ID"].duplicated().sum()),
            "full_row_duplicates":int(orders[list(required)].duplicated().sum()),
            "null_cells":int(orders[list(required)].isna().sum().sum()),
            "orders":int(orders["Order ID"].nunique()),"customers":int(orders["Customer ID"].nunique()),
            "products":int(orders["Product ID"].nunique()),"sales":float(orders["Sales"].sum()),
            "profit":float(orders["Profit"].sum()),"profit_margin":float(orders["Profit"].sum()/orders["Sales"].sum()),
            "quantity":int(orders["Quantity"].sum()),
            "order_date_min":str(orders["Order Date"].min().date()),"order_date_max":str(orders["Order Date"].max().date()),
            "ship_date_type":str(orders["Ship Date"].dtype),
            "ship_date_digit_lengths":{str(k):int(v) for k,v in orders["Ship Date"].astype(str).str.len().value_counts().sort_index().items()},
            "postal_code_original_length_counts":postal_lengths,
            "postal_code_modeling_rule":"Normalize to five-character text with left-zero padding in the Power BI model.",
            "product_ids_with_multiple_product_names":int((orders.groupby("Product ID")["Product Name"].nunique()>1).sum()),
            "product_dimension_resolution":"One row per Product ID; conflicting names resolved alphabetically and deterministically.",
            "geography_dimension_rows":int(orders[["Location","State","Postal Code","Region"]].drop_duplicates().shape[0]),
            "negative_profit_lines":int((orders["Profit"]<0).sum()),
            "discount_min":float(orders["Discount"].min()),"discount_max":float(orders["Discount"].max())
        },
        "returns":{"rows":len(returns),"distinct_returned_orders":int(returns["Order ID"].nunique()),
                   "unmatched_order_ids":int(len(set(returns["Order ID"].astype(str))-set(orders["Order ID"].astype(str)))),
                   "returned_order_rate":float(orders.loc[orders.Is_Returned,"Order ID"].nunique()/orders["Order ID"].nunique())},
        "people":{"duplicate_regions":int(people["Region"].duplicated().sum()),
                  "unmapped_order_regions":sorted(set(orders["Region"])-set(people["Region"]))},
        "limitations":[
            "Ship Date encoding is ambiguous; no shipping duration is calculated.",
            "Returns are order-level flags without refund value, quantity, reason, date, or line allocation.",
            "Currency metadata is not explicitly supplied; confirm currency before publication.",
            "RFM labels are historical heuristic quintile groups, not churn predictions."
        ]
    }
    (docs / "data_quality_report.json").write_text(json.dumps(quality,indent=2),encoding="utf-8")
    print(f"Analysis outputs written to {out.resolve()}")
    print(f"Quality report written to {docs / 'data_quality_report.json'}")

if __name__ == "__main__":
    main()
