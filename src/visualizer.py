from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd

from config import CHART_FILE, CHART_FOLDER


def generate_monthly_sales_chart(monthly_summary_df: pd.DataFrame):
    if monthly_summary_df.empty:
        print("Skipping chart: monthly summary is empty.")
        return None

    required_columns = {"month", "total_revenue"}
    if not required_columns.issubset(monthly_summary_df.columns):
        print("Skipping chart: monthly summary is missing required columns.")
        return None

    CHART_FOLDER.mkdir(parents=True, exist_ok=True)

    plot_df = monthly_summary_df.sort_values("month")
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(
        plot_df["month"],
        plot_df["total_revenue"],
        marker="o",
        linewidth=2,
        color="#2F80ED",
    )
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue")
    ax.set_title("Monthly Revenue Trend")
    ax.grid(axis="y", alpha=0.25)

    for x_val, y_val in zip(plot_df["month"], plot_df["total_revenue"]):
        ax.annotate(
            f"{y_val:,.0f}",
            (x_val, y_val),
            textcoords="offset points",
            xytext=(0, 6),
            ha="center",
            fontsize=8,
        )

    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=150)
    plt.close(fig)

    print(f"Saved chart: {CHART_FILE}")
    return CHART_FILE
