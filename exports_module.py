"""
exports.py
Handles exporting weather analysis reports to CSV and Excel formats.
"""

import os
import pandas as pd
from datetime import datetime

EXPORT_DIR = "exports"
os.makedirs(EXPORT_DIR, exist_ok=True)


def _timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")


# ── CSV Export ────────────────────────────────────────────────────────────────

def export_summary_csv(df: pd.DataFrame, summary: dict) -> str:
    """
    Export a two-section CSV:
      - Sheet 1: KPI summary
      - Sheet 2: Cleaned dataset
    (Written as a single CSV with a separator row.)
    """
    ts   = _timestamp()
    path = os.path.join(EXPORT_DIR, f"weather_report_{ts}.csv")

    kpi_df = pd.DataFrame(list(summary.items()), columns=["Metric", "Value"])

    with open(path, "w", newline="") as f:
        f.write("=== WEATHER ANALYSIS KPI SUMMARY ===\n")
        kpi_df.to_csv(f, index=False)
        f.write("\n=== CLEANED DATASET ===\n")
        df.to_csv(f, index=False)

    print(f"\n  ✅  CSV report exported → {path}")
    return path


def export_monthly_csv(df: pd.DataFrame) -> str:
    """Export a monthly aggregated summary as CSV."""
    ts   = _timestamp()
    path = os.path.join(EXPORT_DIR, f"monthly_summary_{ts}.csv")

    monthly = (
        df.groupby(["Month", "Month_Name"])
        .agg(
            Avg_Temperature=("Temperature", "mean"),
            Max_Temperature=("Temperature", "max"),
            Min_Temperature=("Temperature", "min"),
            Total_Rainfall  =("Rainfall",    "sum"),
            Avg_Humidity    =("Humidity",    "mean"),
            Avg_Wind_Speed  =("Wind_Speed",  "mean"),
        )
        .round(1)
        .reset_index()
        .sort_values("Month")
        .drop(columns="Month")
    )
    monthly.to_csv(path, index=False)
    print(f"  ✅  Monthly CSV exported → {path}")
    return path


# ── Excel Export ──────────────────────────────────────────────────────────────

def export_excel(df: pd.DataFrame, summary: dict) -> str:
    """
    Export a multi-sheet Excel workbook:
      • Summary  – KPI table
      • Monthly  – monthly aggregates
      • Dataset  – full cleaned data
    """
    try:
        import openpyxl  # noqa: F401 (check availability)
    except ImportError:
        print("  ⚠   openpyxl not installed. Run: pip install openpyxl")
        return ""

    ts   = _timestamp()
    path = os.path.join(EXPORT_DIR, f"weather_report_{ts}.xlsx")

    kpi_df = pd.DataFrame(list(summary.items()), columns=["Metric", "Value"])

    monthly = (
        df.groupby(["Month", "Month_Name"])
        .agg(
            Avg_Temperature=("Temperature", "mean"),
            Max_Temperature=("Temperature", "max"),
            Min_Temperature=("Temperature", "min"),
            Total_Rainfall  =("Rainfall",    "sum"),
            Avg_Humidity    =("Humidity",    "mean"),
            Avg_Wind_Speed  =("Wind_Speed",  "mean"),
        )
        .round(1)
        .reset_index()
        .sort_values("Month")
        .drop(columns="Month")
    )

    export_df = df.copy()
    export_df["Date"] = export_df["Date"].dt.strftime("%Y-%m-%d")

    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        kpi_df.to_excel(writer,  sheet_name="Summary",  index=False)
        monthly.to_excel(writer, sheet_name="Monthly",  index=False)
        export_df.to_excel(writer, sheet_name="Dataset", index=False)

    print(f"  ✅  Excel report exported → {path}")
    return path
