from __future__ import annotations

import pandas as pd


def monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty or "month" not in df.columns or "total" not in df.columns:
        return pd.DataFrame()

    agg_map: dict[str, tuple[str, str]] = {
        "transactions": ("total", "count"),
        "total_revenue": ("total", "sum"),
    }
    if "customer" in df.columns:
        agg_map["unique_customers"] = ("customer", "nunique")
    if "quantity" in df.columns:
        agg_map["total_quantity"] = ("quantity", "sum")
    if "avg_price" in df.columns:
        agg_map["avg_unit_price"] = ("avg_price", "mean")

    summary_df = (
        df.groupby("month", as_index=False)
        .agg(**agg_map)
        .sort_values("month")
    )
    summary_df["avg_order_value"] = (
        summary_df["total_revenue"] / summary_df["transactions"].replace(0, pd.NA)
    )

    numeric_cols = summary_df.select_dtypes(include="number").columns
    summary_df[numeric_cols] = summary_df[numeric_cols].round(2)
    return summary_df


def build_dashboard_data(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty or "total" not in df.columns:
        return pd.DataFrame()

    group_cols = ["month"] if "month" in df.columns else []
    if "product" in df.columns:
        group_cols.append("product")
    if not group_cols and "source_file" in df.columns:
        group_cols = ["source_file"]

    if group_cols:
        dashboard_df = (
            df.groupby(group_cols, as_index=False)
            .agg(
                revenue=("total", "sum"),
                orders=("total", "count"),
                unique_customers=("customer", "nunique"),
            )
            .sort_values(group_cols)
        )
    else:
        dashboard_df = pd.DataFrame(
            [
                {
                    "revenue": df["total"].sum(),
                    "orders": df["total"].count(),
                    "unique_customers": df["customer"].nunique(),
                }
            ]
        )

    dashboard_df["avg_order_value"] = (
        dashboard_df["revenue"] / dashboard_df["orders"].replace(0, pd.NA)
    )

    numeric_cols = dashboard_df.select_dtypes(include="number").columns
    dashboard_df[numeric_cols] = dashboard_df[numeric_cols].round(2)
    return dashboard_df
