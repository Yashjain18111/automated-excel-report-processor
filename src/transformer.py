from __future__ import annotations

import pandas as pd


def add_business_columns(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    transformed = df.copy()
    transformed["date"] = pd.to_datetime(transformed["date"], errors="coerce")
    transformed["month"] = transformed["date"].dt.to_period("M").astype(str)
    transformed["year"] = transformed["date"].dt.year

    if {"total", "quantity"}.issubset(transformed.columns):
        transformed["avg_price"] = transformed["total"] / transformed["quantity"].replace(0, pd.NA)

    transformed = transformed.sort_values("date").reset_index(drop=True)
    return transformed
