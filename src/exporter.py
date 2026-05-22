from __future__ import annotations

import pandas as pd

from config import (
    CLEANED_OUTPUT_FILE,
    DASHBOARD_CSV_FILE,
    FINAL_REPORT_FILE,
    MONTHLY_SUMMARY_FILE,
    OUTPUT_FOLDER,
    QUALITY_REPORT_FILE,
)


def export_reports(
    cleaned_df: pd.DataFrame,
    monthly_summary_df: pd.DataFrame,
    dashboard_df: pd.DataFrame,
    quality_metrics: dict[str, int],
) -> None:
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    cleaned_df.to_excel(CLEANED_OUTPUT_FILE, index=False)
    monthly_summary_df.to_excel(MONTHLY_SUMMARY_FILE, index=False)
    dashboard_df.to_csv(DASHBOARD_CSV_FILE, index=False)

    quality_df = pd.DataFrame([quality_metrics])
    quality_df.to_csv(QUALITY_REPORT_FILE, index=False)

    with pd.ExcelWriter(FINAL_REPORT_FILE, engine="openpyxl") as writer:
        cleaned_df.to_excel(writer, sheet_name="cleaned_data", index=False)
        monthly_summary_df.to_excel(writer, sheet_name="monthly_summary", index=False)
        dashboard_df.to_excel(writer, sheet_name="dashboard_data", index=False)
        quality_df.to_excel(writer, sheet_name="data_quality", index=False)

    print(f"Saved cleaned data: {CLEANED_OUTPUT_FILE}")
    print(f"Saved monthly summary: {MONTHLY_SUMMARY_FILE}")
    print(f"Saved dashboard CSV: {DASHBOARD_CSV_FILE}")
    print(f"Saved quality report: {QUALITY_REPORT_FILE}")
    print(f"Saved final report workbook: {FINAL_REPORT_FILE}")
