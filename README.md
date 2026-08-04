# 🌤 Weather Data Analysis System

A beginner-friendly Python project to load, clean, analyse, visualise, and export weather data.
Perfect for internship portfolios and entry-level data-science résumés.

---

## 📁 Project Structure

```
weather_data_analysis/
│
├── main.py               ← Run this to start the app
├── preprocessing.py      ← Data loading & cleaning
├── analysis.py           ← Statistical analysis & KPIs
├── visualization.py      ← Charts (Matplotlib / Seaborn)
├── exports_module.py     ← CSV & Excel export
├── generate_dataset.py   ← One-time dataset generator
├── weather_dataset.csv   ← Sample dataset (auto-generated)
│
├── reports/              ← Saved chart images (PNG)
└── exports/              ← Exported CSV / Excel reports
```

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn tabulate openpyxl
```

### 2. Run the Application

```bash
cd weather_data_analysis
python main.py
```

> The sample dataset is auto-generated on first run.

---

## 🗂 Menu Options

| # | Option | Description |
|---|--------|-------------|
| 1 | Load Dataset | Import CSV into memory |
| 2 | Preview & Validate | Show first rows + missing-value report |
| 3 | Clean Data | Remove duplicates, fill NaNs, parse dates |
| 4 | Analyze Temperature | Avg / Max / Min + monthly table |
| 5 | Analyze Rainfall | Total / daily avg + monthly table |
| 6 | Analyze Humidity | Distribution stats |
| 7 | Analyze Wind Speed | Max / avg + windiest day |
| 8 | Analyze Conditions | Frequency count & share |
| 9 | View All Charts | Generate & save 6 PNG charts |
| 10 | Full Summary Report | All KPIs + seasonal breakdown |
| 11 | Export CSV | Save KPI + dataset to CSV |
| 12 | Export Excel | Multi-sheet .xlsx workbook |
| 0 | Exit | Quit |

---

## 📊 Charts Generated

| Chart | File |
|-------|------|
| Daily temperature trend | `reports/temperature_trend.png` |
| Monthly rainfall bar chart | `reports/rainfall_bar.png` |
| Humidity histogram + KDE | `reports/humidity_distribution.png` |
| Monthly wind speed line | `reports/wind_speed.png` |
| Weather condition pie chart | `reports/condition_pie.png` |
| Correlation heatmap | `reports/correlation_heatmap.png` |

---

## 🗄 Dataset Fields

| Column | Type | Example |
|--------|------|---------|
| Date | `YYYY-MM-DD` | `2025-06-15` |
| Location | string | `Bangalore` |
| Temperature | float (°C) | `31.4` |
| Humidity | int (%) | `72` |
| Rainfall | float (mm) | `8.5` |
| Wind_Speed | float (km/h) | `14.2` |
| Pressure | int (hPa) | `1013` |
| Weather_Condition | string | `Cloudy` |

---

## 📦 Dependencies

```
pandas       – data manipulation
numpy        – numerical operations
matplotlib   – plotting
seaborn      – statistical charts
tabulate     – pretty console tables
openpyxl     – Excel export (optional)
```

---

## 💡 Key Learning Concepts

- `pandas.read_csv()` — loading tabular data
- `df.drop_duplicates()` — removing duplicate rows
- `df.fillna()` — handling missing values
- `pd.to_datetime()` — parsing date strings
- `df.groupby().agg()` — aggregation & summaries
- `matplotlib.pyplot` — custom charts
- `seaborn` — statistical visualisations

---

## 📝 Author Notes

This project is intentionally simple and well-commented so that beginners can:

1. Read every function and understand what it does.
2. Modify the dataset path to use their own CSV.
3. Add new analysis functions in `analysis.py` without breaking anything.
4. Use it as a starting point for more advanced projects (e.g., adding a SQLite backend or a Tkinter GUI).
