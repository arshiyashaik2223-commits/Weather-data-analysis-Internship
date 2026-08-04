"""
visualization.py
Generates and saves all charts using Matplotlib and Seaborn.
"""

import os
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns
import pandas as pd

# ── Style setup ───────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
CHART_DIR = "reports"
os.makedirs(CHART_DIR, exist_ok=True)

COLORS = {
    "blue"   : "#4A90D9",
    "orange" : "#F5A623",
    "green"  : "#7ED321",
    "red"    : "#D0021B",
    "purple" : "#9B59B6",
    "teal"   : "#1ABC9C",
}


# ── Individual Charts ─────────────────────────────────────────────────────────

def plot_temperature_trend(df: pd.DataFrame) -> str:
    """Line chart: daily average temperature over the year."""
    # Aggregate to daily average across all locations
    daily = df.groupby("Date")["Temperature"].mean().reset_index()

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(daily["Date"], daily["Temperature"],
            color=COLORS["red"], linewidth=1.5, alpha=0.8)
    ax.fill_between(daily["Date"], daily["Temperature"],
                    alpha=0.15, color=COLORS["red"])

    ax.set_title("Daily Average Temperature Trend", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Date", fontsize=11)
    ax.set_ylabel("Temperature (°C)", fontsize=11)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    plt.xticks(rotation=45)
    plt.tight_layout()

    path = os.path.join(CHART_DIR, "temperature_trend.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"  📊  Saved → {path}")
    return path


def plot_rainfall_bar(df: pd.DataFrame) -> str:
    """Bar chart: total monthly rainfall."""
    monthly = (
        df.groupby(["Month", "Month_Name"])["Rainfall"]
        .sum().reset_index().sort_values("Month")
    )

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(monthly["Month_Name"], monthly["Rainfall"],
                  color=COLORS["blue"], edgecolor="white", linewidth=0.7)

    # Value labels on bars
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax.text(bar.get_x() + bar.get_width() / 2, height + 1,
                    f"{height:.0f}", ha="center", va="bottom", fontsize=8)

    ax.set_title("Monthly Total Rainfall", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Month", fontsize=11)
    ax.set_ylabel("Rainfall (mm)", fontsize=11)
    plt.tight_layout()

    path = os.path.join(CHART_DIR, "rainfall_bar.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"  📊  Saved → {path}")
    return path


def plot_humidity_distribution(df: pd.DataFrame) -> str:
    """Histogram + KDE: distribution of humidity readings."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["Humidity"], bins=20, kde=True,
                 color=COLORS["teal"], edgecolor="white", ax=ax)

    ax.axvline(df["Humidity"].mean(), color=COLORS["orange"],
               linestyle="--", linewidth=1.8, label=f"Mean: {df['Humidity'].mean():.1f}%")
    ax.legend(fontsize=10)
    ax.set_title("Humidity Distribution", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Humidity (%)", fontsize=11)
    ax.set_ylabel("Frequency", fontsize=11)
    plt.tight_layout()

    path = os.path.join(CHART_DIR, "humidity_distribution.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"  📊  Saved → {path}")
    return path


def plot_wind_speed(df: pd.DataFrame) -> str:
    """Line chart: monthly average wind speed."""
    monthly = (
        df.groupby(["Month", "Month_Name"])["Wind_Speed"]
        .mean().reset_index().sort_values("Month")
    )

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(monthly["Month_Name"], monthly["Wind_Speed"],
            marker="o", color=COLORS["purple"],
            linewidth=2, markersize=7)

    ax.fill_between(range(len(monthly)), monthly["Wind_Speed"],
                    alpha=0.15, color=COLORS["purple"])
    ax.set_xticks(range(len(monthly)))
    ax.set_xticklabels(monthly["Month_Name"])
    ax.set_title("Monthly Average Wind Speed", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Month", fontsize=11)
    ax.set_ylabel("Wind Speed (km/h)", fontsize=11)
    plt.tight_layout()

    path = os.path.join(CHART_DIR, "wind_speed.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"  📊  Saved → {path}")
    return path


def plot_condition_pie(df: pd.DataFrame) -> str:
    """Pie chart: weather condition share."""
    counts = df["Weather_Condition"].value_counts()
    palette = list(COLORS.values())[:len(counts)]

    fig, ax = plt.subplots(figsize=(8, 6))
    wedges, texts, autotexts = ax.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        colors=palette,
        startangle=140,
        pctdistance=0.82,
        wedgeprops=dict(edgecolor="white", linewidth=1.5),
    )
    for at in autotexts:
        at.set_fontsize(9)

    ax.set_title("Weather Condition Distribution", fontsize=14, fontweight="bold", pad=12)
    plt.tight_layout()

    path = os.path.join(CHART_DIR, "condition_pie.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"  📊  Saved → {path}")
    return path


def plot_heatmap(df: pd.DataFrame) -> str:
    """Heatmap: correlation matrix of numeric columns."""
    numeric = df[["Temperature", "Humidity", "Rainfall", "Wind_Speed", "Pressure"]]
    corr    = numeric.corr()

    fig, ax = plt.subplots(figsize=(7, 6))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
                linewidths=0.5, ax=ax, square=True, cbar_kws={"shrink": 0.8})
    ax.set_title("Weather Variable Correlation Heatmap",
                 fontsize=13, fontweight="bold", pad=12)
    plt.tight_layout()

    path = os.path.join(CHART_DIR, "correlation_heatmap.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"  📊  Saved → {path}")
    return path


# ── Generate all at once ──────────────────────────────────────────────────────

def generate_all_charts(df: pd.DataFrame) -> list:
    """Generate every chart and return a list of saved file paths."""
    print(f"\n  Generating charts …\n")
    paths = [
        plot_temperature_trend(df),
        plot_rainfall_bar(df),
        plot_humidity_distribution(df),
        plot_wind_speed(df),
        plot_condition_pie(df),
        plot_heatmap(df),
    ]
    print(f"\n  ✅  {len(paths)} chart(s) saved to '{CHART_DIR}/'")
    return paths
