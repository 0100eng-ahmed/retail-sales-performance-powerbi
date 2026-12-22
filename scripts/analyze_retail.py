"""Reproducible aggregate analysis for the Retail Sales BI project.
Usage: python scripts/analyze_retail.py path/to/workbook.xlsx --output .
"""
from pathlib import Path
import argparse, json
import pandas as pd

def main():
    p = argparse.ArgumentParser()
    p.add_argument("workbook")
    p.add_argument("--output", default=".")
    a = p.parse_args()
    root = Path(a.output)
    (root / "analysis").mkdir(parents=True, exist_ok=True)
    (root / "documentation").mkdir(parents=True, exist_ok=True)
    orders = pd.read_excel(a.workbook, sheet_name="Orders")
    returns = pd.read_excel(a.workbook, sheet_name="Return")
    people = pd.read_excel(a.workbook, sheet_name="People")
    orders["Order Year"] = orders["Order Date"].dt.year
    orders["Order Month"] = orders["Order Date"].dt.to_period("M").astype(str)
    order_return_ids = set(returns["Order ID"].dropna().astype(str))
    orders["Is Returned"] = orders["Order ID"].astype(str).isin(order_return_ids)

    def agg(keys, filename):
        d = orders.groupby(keys, dropna=False).agg(
            Orders=("Order ID", "nunique"), Sales=("Sales", "sum"),
            Profit=("Profit", "sum"), Quantity=("Quantity", "sum")
        ).reset_index()
        d["Profit_Margin"] = d["Profit"] / d["Sales"]
        d.to_csv(root / "analysis" / filename, index=False)

    for key, filename in [
        ("Category", "sales_by_category.csv"),
        ("Sub-Category", "sales_by_subcategory.csv"),
        ("Region", "sales_by_region.csv"),
        ("Segment", "sales_by_segment.csv"),
        ("Ship Mode", "sales_by_ship_mode.csv"),
        ("State", "sales_by_state.csv")
    ]:
        agg([key], filename)

    annual = orders.groupby("Order Year").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"), Quantity=("Quantity", "sum")
    ).reset_index()
    annual["Sales_YoY_Pct"] = annual["Sales"].pct_change()
    annual["Profit_YoY_Pct"] = annual["Profit"].pct_change()
    annual.to_csv(root / "analysis" / "annual_performance.csv", index=False)

    monthly = orders.groupby("Order Month").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"), Quantity=("Quantity", "sum")
    ).reset_index()
    monthly.to_csv(root / "analysis" / "monthly_performance.csv", index=False)

    discount = orders.groupby("Discount").agg(
        Lines=("Row ID", "count"), Sales=("Sales", "sum"), Profit=("Profit", "sum")
    ).reset_index()
    discount["Profit_Margin"] = discount["Profit"] / discount["Sales"]
    discount.to_csv(root / "analysis" / "discount_performance.csv", index=False)

    returned = orders.groupby("Is Returned").agg(
        Lines=("Row ID", "count"), Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"), Profit=("Profit", "sum")
    ).reset_index()
    returned.to_csv(root / "analysis" / "return_status_summary.csv", index=False)

    quality = {
        "orders_rows": len(orders), "orders_source_columns": 20,
        "return_rows": len(returns), "people_rows": len(people),
        "order_date_range": [str(orders["Order Date"].min().date()), str(orders["Order Date"].max().date())],
        "null_cells_in_orders": int(orders.iloc[:, :20].isna().sum().sum()),
        "duplicate_full_rows": int(orders.iloc[:, :20].duplicated().sum()),
        "duplicate_row_id": int(orders["Row ID"].duplicated().sum()),
        "distinct_orders": int(orders["Order ID"].nunique()),
        "distinct_customers": int(orders["Customer ID"].nunique()),
        "distinct_products": int(orders["Product ID"].nunique()),
        "ship_date_type": str(orders["Ship Date"].dtype),
        "ship_date_string_length_counts": {str(k): int(v) for k, v in orders["Ship Date"].astype(str).str.len().value_counts().sort_index().items()},
        "unmatched_return_order_ids": int((~returns["Order ID"].astype(str).isin(set(orders["Order ID"].astype(str)))).sum()),
        "duplicate_return_order_ids": int(returns["Order ID"].duplicated().sum()),
        "regions_missing_from_people": sorted(set(orders["Region"]) - set(people["Region"])),
        "limitations": ["Ship Date encoding is ambiguous; no shipping duration is calculated.",
                        "Returns are order-level flags without refund value, quantity, reason, date, or line allocation.",
                        "Currency metadata is not explicitly supplied; confirm currency before publication."]
    }
    (root / "documentation" / "data_quality_report.json").write_text(json.dumps(quality, indent=2), encoding="utf-8")
    print("Aggregate analysis and quality report written to", root)

if __name__ == "__main__":
    main()
