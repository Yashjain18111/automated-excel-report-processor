from cleaner import clean_data
from config import CHART_FOLDER, OUTPUT_FOLDER
from exporter import export_reports
from loader import load_excel_files, merge_dataframes
from summarizer import build_dashboard_data, monthly_summary
from transformer import add_business_columns
from visualizer import generate_monthly_sales_chart


def run_pipeline() -> None:
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    CHART_FOLDER.mkdir(parents=True, exist_ok=True)

    all_dataframes = load_excel_files()
    if not all_dataframes:
        print("Pipeline stopped: no data loaded.")
        return

    merged_df = merge_dataframes(all_dataframes)

    cleaned_df, quality_metrics = clean_data(merged_df)
    if cleaned_df.empty:
        print("Pipeline stopped: all rows were removed during cleaning.")
        return

    transformed_df = add_business_columns(cleaned_df)
    monthly_summary_df = monthly_summary(transformed_df)
    dashboard_df = build_dashboard_data(transformed_df)

    generate_monthly_sales_chart(monthly_summary_df)
    export_reports(
        cleaned_df=transformed_df,
        monthly_summary_df=monthly_summary_df,
        dashboard_df=dashboard_df,
        quality_metrics=quality_metrics,
    )

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()
