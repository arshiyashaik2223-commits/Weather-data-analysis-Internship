"""
preprocessing.py
Handles all data cleaning and preparation steps.
"""

import pandas as pd
import numpy as np


# ── Public API ───────────────────────────────────────────────────────────────

def load_dataset(filepath: str) -> pd.DataFrame:
    """
    Load a CSV weather dataset into a Pandas DataFrame.
    Returns the raw DataFrame on success, or None on failure.
    """
    try:
        df = pd.read_csv(filepath)
        print(f"\n✅  Dataset loaded successfully from '{filepath}'")
        print(f"    Total records (raw): {len(df)}")
        return df
    except FileNotFoundError:
        print(f"\n❌  File not found: {filepath}")
        return None
    except Exception as e:
        print(f"\n❌  Error loading dataset: {e}")
        return None


def preview_dataset(df: pd.DataFrame, n: int = 5) -> None:
    """Display the first n rows and basic column info."""
    print(f"\n{'─'*60}")
    print("  DATASET PREVIEW")
    print(f"{'─'*60}")
    print(df.head(n).to_string(index=False))
    print(f"\n  Columns : {list(df.columns)}")
    print(f"  Shape   : {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"{'─'*60}")


def validate_dataset(df: pd.DataFrame) -> None:
    """Print a simple quality report: missing values, dtypes, duplicates."""
    print(f"\n{'─'*60}")
    print("  DATA QUALITY REPORT")
    print(f"{'─'*60}")
    print(f"  Duplicate rows  : {df.duplicated().sum()}")
    print(f"  Missing values  :\n")
    missing = df.isnull().sum()
    for col, cnt in missing.items():
        pct = (cnt / len(df)) * 100
        status = "✓" if cnt == 0 else "⚠"
        print(f"    {status}  {col:<22} {cnt:>4} missing  ({pct:.1f} %)")
    print(f"{'─'*60}")


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Full cleaning pipeline:
      1. Remove exact duplicate rows.
      2. Parse Date column to datetime.
      3. Convert numeric columns; coerce bad values to NaN.
      4. Fill missing numeric values with column medians.
      5. Fill missing Weather_Condition with mode.
      6. Add helper columns: Month, Month_Name, Season.
    Returns the cleaned DataFrame.
    """
    original_len = len(df)

    # 1. Drop duplicates
    df = df.drop_duplicates()
    dropped = original_len - len(df)
    print(f"\n  🗑   Dropped {dropped} duplicate row(s).")

    # 2. Parse dates
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    bad_dates = df["Date"].isna().sum()
    if bad_dates:
        print(f"  ⚠   {bad_dates} row(s) had unparseable dates → dropped.")
        df = df.dropna(subset=["Date"])

    # 3. Numeric columns
    numeric_cols = ["Temperature", "Humidity", "Rainfall", "Wind_Speed", "Pressure"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # 4. Fill missing numerics with median
    for col in numeric_cols:
        if col in df.columns and df[col].isna().sum() > 0:
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            print(f"  ✔   '{col}' missing values filled with median ({median_val:.1f})")

    # 5. Fill missing condition with mode
    if "Weather_Condition" in df.columns:
        mode_val = df["Weather_Condition"].mode()[0]
        df["Weather_Condition"] = df["Weather_Condition"].fillna(mode_val)

    # 6. Helper columns
    df["Month"]      = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.strftime("%b")
    df["Season"]     = df["Month"].apply(_get_season)

    print(f"\n  ✅  Cleaning complete. Records remaining: {len(df)}")
    return df.reset_index(drop=True)


# ── Helpers ──────────────────────────────────────────────────────────────────

def _get_season(month: int) -> str:
    """Map a month number to an Indian meteorological season."""
    if month in (3, 4, 5):
        return "Summer"
    elif month in (6, 7, 8, 9):
        return "Monsoon"
    elif month in (10, 11):
        return "Post-Monsoon"
    else:
        return "Winter"
