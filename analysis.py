"""
analysis.py
All statistical analysis and KPI calculations for weather data.
"""

import pandas as pd
from tabulate import tabulate


# ── Temperature ───────────────────────────────────────────────────────────────

def analyze_temperature(df: pd.DataFrame) -> dict:
    """Return a dict of temperature KPIs and also pretty-print them."""
    col = "Temperature"
    stats = {
        "Average Temperature (°C)"   : round(df[col].mean(), 1),
        "Highest Temperature (°C)"   : round(df[col].max(), 1),
        "Lowest Temperature (°C)"    : round(df[col].min(), 1),
        "Std Deviation (°C)"         : round(df[col].std(), 1),
    }

    # Find date of extremes (take first occurrence)
    hottest_row  = df.loc[df[col].idxmax()]
    coldest_row  = df.loc[df[col].idxmin()]
    stats["Hottest Day"]  = str(hottest_row["Date"].date())
    stats["Coldest Day"]  = str(coldest_row["Date"].date())

    _print_section("TEMPERATURE ANALYSIS", stats)
    return stats


def monthly_temperature(df: pd.DataFrame) -> pd.DataFrame:
    """Monthly average, max, and min temperatures."""
    monthly = (
        df.groupby(["Month", "Month_Name"])["Temperature"]
        .agg(Avg="mean", Max="max", Min="min")
        .round(1)
        .reset_index()
        .sort_values("Month")
    )
    print(f"\n  Monthly Temperature Summary\n")
    print(tabulate(
        monthly[["Month_Name", "Avg", "Max", "Min"]],
        headers=["Month", "Avg (°C)", "Max (°C)", "Min (°C)"],
        tablefmt="rounded_outline",
        showindex=False,
    ))
    return monthly


# ── Rainfall ─────────────────────────────────────────────────────────────────

def analyze_rainfall(df: pd.DataFrame) -> dict:
    """Return rainfall KPIs and pretty-print them."""
    col = "Rainfall"
    rainy_days = (df[col] > 0).sum()
    stats = {
        "Total Rainfall (mm)"        : round(df[col].sum(), 1),
        "Average Daily Rainfall (mm)": round(df[col].mean(), 2),
        "Maximum Rainfall in a Day"  : round(df[col].max(), 1),
        "Rainy Days"                 : int(rainy_days),
        "Dry Days"                   : int(len(df) - rainy_days),
    }
    _print_section("RAINFALL ANALYSIS", stats)
    return stats


def monthly_rainfall(df: pd.DataFrame) -> pd.DataFrame:
    """Total rainfall per month."""
    monthly = (
        df.groupby(["Month", "Month_Name"])["Rainfall"]
        .sum()
        .round(1)
        .reset_index()
        .sort_values("Month")
        .rename(columns={"Rainfall": "Total_Rainfall"})
    )
    print(f"\n  Monthly Rainfall Summary\n")
    print(tabulate(
        monthly[["Month_Name", "Total_Rainfall"]],
        headers=["Month", "Total Rainfall (mm)"],
        tablefmt="rounded_outline",
        showindex=False,
    ))
    return monthly


# ── Humidity ──────────────────────────────────────────────────────────────────

def analyze_humidity(df: pd.DataFrame) -> dict:
    """Return humidity KPIs and pretty-print them."""
    col = "Humidity"
    stats = {
        "Average Humidity (%)"  : round(df[col].mean(), 1),
        "Maximum Humidity (%)"  : round(df[col].max(), 1),
        "Minimum Humidity (%)"  : round(df[col].min(), 1),
        "High Humidity Days (>80 %)": int((df[col] > 80).sum()),
        "Low Humidity Days (<40 %)" : int((df[col] < 40).sum()),
    }
    _print_section("HUMIDITY ANALYSIS", stats)
    return stats


# ── Wind Speed ────────────────────────────────────────────────────────────────

def analyze_wind(df: pd.DataFrame) -> dict:
    """Return wind speed KPIs and pretty-print them."""
    col = "Wind_Speed"
    windy_row = df.loc[df[col].idxmax()]
    stats = {
        "Average Wind Speed (km/h)": round(df[col].mean(), 1),
        "Maximum Wind Speed (km/h)": round(df[col].max(), 1),
        "Minimum Wind Speed (km/h)": round(df[col].min(), 1),
        "Windiest Day"             : str(windy_row["Date"].date()),
    }
    _print_section("WIND SPEED ANALYSIS", stats)
    return stats


# ── Conditions ────────────────────────────────────────────────────────────────

def analyze_conditions(df: pd.DataFrame) -> pd.Series:
    """Frequency count of each weather condition."""
    counts = df["Weather_Condition"].value_counts()
    total  = len(df)
    table  = [(cond, cnt, f"{(cnt/total)*100:.1f} %")
              for cond, cnt in counts.items()]
    print(f"\n  {'─'*40}")
    print("  WEATHER CONDITION FREQUENCY")
    print(f"  {'─'*40}")
    print(tabulate(table,
                   headers=["Condition", "Days", "Share"],
                   tablefmt="rounded_outline"))
    return counts


# ── Full Summary Report ───────────────────────────────────────────────────────

def generate_summary_report(df: pd.DataFrame) -> dict:
    """Compile all KPIs into a single summary dict and display as a table."""
    report = {}
    report.update(analyze_temperature(df))
    report.update(analyze_rainfall(df))
    report.update(analyze_humidity(df))
    report.update(analyze_wind(df))

    print(f"\n{'═'*60}")
    print("  FULL WEATHER SUMMARY REPORT")
    print(f"{'═'*60}")
    rows = [(k, v) for k, v in report.items()]
    print(tabulate(rows, headers=["Metric", "Value"],
                   tablefmt="rounded_outline"))

    # Seasonal breakdown
    seasonal = (
        df.groupby("Season")
        .agg(
            Avg_Temp=("Temperature", "mean"),
            Total_Rain=("Rainfall", "sum"),
            Avg_Humidity=("Humidity", "mean"),
        )
        .round(1)
        .reset_index()
    )
    print(f"\n  Seasonal Breakdown\n")
    print(tabulate(seasonal,
                   headers=["Season", "Avg Temp (°C)", "Total Rain (mm)", "Avg Humidity (%)"],
                   tablefmt="rounded_outline",
                   showindex=False))
    return report


# ── Private helpers ───────────────────────────────────────────────────────────

def _print_section(title: str, stats: dict) -> None:
    """Pretty-print a KPI section."""
    print(f"\n  {'─'*45}")
    print(f"  {title}")
    print(f"  {'─'*45}")
    for k, v in stats.items():
        print(f"  {k:<35} : {v}")
    print(f"  {'─'*45}")
