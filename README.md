# Automated Excel Report Processor

A Python-based reporting pipeline that ingests multiple Excel files, cleans and validates records, generates monthly business summaries, creates charts, and exports dashboard-ready outputs.

## Why this project is strong for interviews

This project demonstrates practical skills companies care about:

- **Automation:** removes manual Excel consolidation work.
- **Reporting:** produces reusable monthly summaries and final reports.
- **Operational workflow support:** standardizes messy operational data.
- **Business process improvement:** turns raw files into decision-ready outputs.

## Project workflow

1. **Load input files** from `input/*.xlsx`.
2. **Merge datasets** into one unified DataFrame.
3. **Clean and validate data**
   - standardize column names
   - validate required columns (`date`, `customer`, `total`)
   - convert data types
   - remove null/invalid rows
   - remove duplicates
   - filter negative totals
4. **Transform for business use**
   - add `month`, `year`, and `avg_price`
5. **Generate summaries**
   - monthly revenue and operational KPIs
   - dashboard-friendly grouped dataset
6. **Create visuals**
   - monthly revenue trend chart
7. **Export outputs**
   - cleaned Excel file
   - monthly summary Excel
   - dashboard CSV
   - data quality report
   - multi-sheet final report workbook

## Input and output structure

```text
excel_report_processor/
├── input/
├── output/
│   └── charts/
└── src/
```

## Tech stack

- `pandas` for data processing
- `openpyxl` / `xlsxwriter` for Excel outputs
- `matplotlib` for charting
- Optional: connect output CSV to Power BI for interactive dashboards

## Setup

1. Create and activate virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

From project root:

```bash
python src/main.py
```

## Generated outputs

After running, check `output/`:

- `cleaned_data.xlsx`
- `monthly_summary.xlsx`
- `dashboard_data.csv`
- `data_quality_report.csv`
- `final_report.xlsx` (multiple sheets)
- `charts/monthly_sales_chart.png`

## Interview talking points (use these)

- Designed a **modular ETL-style pipeline** (`loader`, `cleaner`, `transformer`, `summarizer`, `visualizer`, `exporter`).
- Added **data quality metrics** to show reliability and auditability.
- Built outputs for both **business users** (Excel report) and **analytics tools** (CSV for dashboards).
- Ensured pipeline is reusable and easy to extend with new KPIs/charts.

## Next improvements (optional)

- Add unit tests for cleaning and aggregation logic.
- Add a CLI (`--input`, `--output`) for configurable runs.
- Add structured logging instead of print statements.
- Add a Power BI dashboard file for final presentation polish.