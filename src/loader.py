from __future__ import annotations

import pandas as pd

from config import INPUT_FILE_PATTERN, INPUT_FOLDER


def load_excel_files() -> list[pd.DataFrame]:
    excel_files = sorted(INPUT_FOLDER.glob(INPUT_FILE_PATTERN))
    dataframes: list[pd.DataFrame] = []

    if not excel_files:
        print(f"No Excel files found in {INPUT_FOLDER}")
        return dataframes

    print(f"Found {len(excel_files)} Excel files in {INPUT_FOLDER}")
    for file in excel_files:
        try:
            df = pd.read_excel(file)
            df["source_file"] = file.name
            print(f"Loaded {file.name} with shape {df.shape}")
            dataframes.append(df)
        except Exception as exc:
            print(f"Skipping {file.name}: {exc}")

    print(f"Total rows across all files: {sum(df.shape[0] for df in dataframes)}")
    return dataframes


def merge_dataframes(dataframes: list[pd.DataFrame]) -> pd.DataFrame:
    if not dataframes:
        return pd.DataFrame()

    merged_df = pd.concat(dataframes, ignore_index=True)
    print(f"Merged dataset shape: {merged_df.shape}")
    return merged_df
