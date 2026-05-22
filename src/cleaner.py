from __future__ import annotations

import pandas as pd

from config import REQUIRED_COLUMNS


def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    cleaned = df.copy()
    cleaned.columns = [col.strip().lower() for col in cleaned.columns]

    quality_metrics: dict[str, int] = {
        "initial_rows": int(len(cleaned)),
        "missing_required_columns": 0,
        "dropped_invalid_dates": 0,
        "dropped_invalid_customers": 0,
        "dropped_invalid_totals": 0,
        "dropped_duplicates": 0,
        "dropped_negative_totals": 0,
        "final_rows": 0,
    }

    missing = REQUIRED_COLUMNS - set(cleaned.columns)
    if missing:
        quality_metrics["missing_required_columns"] = len(missing)
        print(f"Cannot process data: missing required columns {sorted(missing)}")
        return pd.DataFrame(), quality_metrics

    cleaned["date"] = pd.to_datetime(cleaned["date"], errors="coerce")
    cleaned["total"] = pd.to_numeric(cleaned["total"], errors="coerce")

    if "quantity" in cleaned.columns:
        cleaned["quantity"] = pd.to_numeric(cleaned["quantity"], errors="coerce")
    if "price" in cleaned.columns:
        cleaned["price"] = pd.to_numeric(cleaned["price"], errors="coerce")

    if {"quantity", "price"}.issubset(cleaned.columns):
        fill_total_mask = (
            cleaned["total"].isna()
            & cleaned["quantity"].notna()
            & cleaned["price"].notna()
        )
        cleaned.loc[fill_total_mask, "total"] = (
            cleaned.loc[fill_total_mask, "quantity"]
            * cleaned.loc[fill_total_mask, "price"]
        )

    customer_text = cleaned["customer"].astype(str).str.strip()
    invalid_customer_mask = customer_text.eq("") | customer_text.str.lower().eq("nan")

    quality_metrics["dropped_invalid_dates"] = int(cleaned["date"].isna().sum())
    quality_metrics["dropped_invalid_customers"] = int(invalid_customer_mask.sum())
    quality_metrics["dropped_invalid_totals"] = int(cleaned["total"].isna().sum())

    valid_rows_mask = (
        cleaned["date"].notna()
        & (~invalid_customer_mask)
        & cleaned["total"].notna()
    )
    cleaned = cleaned.loc[valid_rows_mask].copy()

    before_dedup = len(cleaned)
    cleaned = cleaned.drop_duplicates().copy()
    quality_metrics["dropped_duplicates"] = int(before_dedup - len(cleaned))

    before_positive_filter = len(cleaned)
    cleaned = cleaned.loc[cleaned["total"] > 0].copy()
    quality_metrics["dropped_negative_totals"] = int(
        before_positive_filter - len(cleaned)
    )

    quality_metrics["final_rows"] = int(len(cleaned))
    return cleaned, quality_metrics
