from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FOLDER = BASE_DIR / "input"
OUTPUT_FOLDER = BASE_DIR / "output"
CHART_FOLDER = OUTPUT_FOLDER / "charts"

INPUT_FILE_PATTERN = "*.xlsx"

REQUIRED_COLUMNS = {"date", "customer", "total"}

CLEANED_OUTPUT_FILE = OUTPUT_FOLDER / "cleaned_data.xlsx"
MONTHLY_SUMMARY_FILE = OUTPUT_FOLDER / "monthly_summary.xlsx"
DASHBOARD_CSV_FILE = OUTPUT_FOLDER / "dashboard_data.csv"
FINAL_REPORT_FILE = OUTPUT_FOLDER / "final_report.xlsx"
QUALITY_REPORT_FILE = OUTPUT_FOLDER / "data_quality_report.csv"
CHART_FILE = CHART_FOLDER / "monthly_sales_chart.png"
