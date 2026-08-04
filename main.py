"""
main.py
Entry point for the Weather Data Analysis System.
Run:  python main.py
"""

import os
import sys

# ── Third-party imports ───────────────────────────────────────────────────────
try:
    import pandas as pd
except ImportError:
    sys.exit("❌  pandas not found. Run: pip install pandas numpy matplotlib seaborn tabulate")

import preprocessing   as prep
import analysis        as ana
import visualization   as viz
import exports_module  as exp


# ── App state (simple globals) ────────────────────────────────────────────────
_df        = None   # raw DataFrame
_clean_df  = None   # cleaned DataFrame
_summary   = {}     # last generated KPI summary
DATASET    = "weather_dataset.csv"


# ── Banner ────────────────────────────────────────────────────────────────────

def _banner() -> None:
    print("""
╔══════════════════════════════════════════════════════════════╗
║          🌤   WEATHER DATA ANALYSIS SYSTEM  🌧               ║
║          Beginner-Friendly Python Analytics Project          ║
╚══════════════════════════════════════════════════════════════╝
""")


# ── Menu ──────────────────────────────────────────────────────────────────────

MENU = """
  ┌─────────────────────────────────────────┐
  │           MAIN MENU                     │
  ├─────────────────────────────────────────┤
  │  1.  Load Dataset                       │
  │  2.  Preview & Validate Dataset         │
  │  3.  Clean Data                         │
  │  4.  Analyze Temperature                │
  │  5.  Analyze Rainfall                   │
  │  6.  Analyze Humidity                   │
  │  7.  Analyze Wind Speed                 │
  │  8.  Analyze Weather Conditions         │
  │  9.  View All Charts                    │
  │  10. Generate Full Summary Report       │
  │  11. Export Report (CSV)                │
  │  12. Export Report (Excel)              │
  │  0.  Exit                               │
  └─────────────────────────────────────────┘
"""


def _prompt() -> str:
    return input("\n  Enter choice: ").strip()


def _need_data() -> bool:
    """Warn if dataset not loaded yet."""
    if _df is None:
        print("\n  ⚠   Please load the dataset first (option 1).")
        return True
    return False


def _need_clean() -> bool:
    """Warn if data hasn't been cleaned yet."""
    if _clean_df is None:
        print("\n  ⚠   Please clean the data first (option 3).")
        return True
    return False


# ── Menu handlers ─────────────────────────────────────────────────────────────

def handle_load():
    global _df, _clean_df
    path = input(f"\n  Dataset path (press Enter for default '{DATASET}'): ").strip()
    if not path:
        path = DATASET
    loaded = prep.load_dataset(path)
    if loaded is not None:
        _df       = loaded
        _clean_df = None      # reset cleaned copy


def handle_preview():
    if _need_data(): return
    prep.preview_dataset(_df)
    prep.validate_dataset(_df)


def handle_clean():
    global _clean_df
    if _need_data(): return
    print("\n  Cleaning dataset …")
    _clean_df = prep.clean_dataset(_df.copy())


def handle_temperature():
    if _need_clean(): return
    ana.analyze_temperature(_clean_df)
    ana.monthly_temperature(_clean_df)


def handle_rainfall():
    if _need_clean(): return
    ana.analyze_rainfall(_clean_df)
    ana.monthly_rainfall(_clean_df)


def handle_humidity():
    if _need_clean(): return
    ana.analyze_humidity(_clean_df)


def handle_wind():
    if _need_clean(): return
    ana.analyze_wind(_clean_df)


def handle_conditions():
    if _need_clean(): return
    ana.analyze_conditions(_clean_df)


def handle_charts():
    if _need_clean(): return
    viz.generate_all_charts(_clean_df)
    print("\n  Charts are saved in the 'reports/' folder.")


def handle_report():
    global _summary
    if _need_clean(): return
    _summary = ana.generate_summary_report(_clean_df)
    print("\n  ✅  Full summary report generated successfully.")


def handle_export_csv():
    if _need_clean(): return
    if not _summary:
        print("\n  ℹ   Generating summary first …")
        _summary = ana.generate_summary_report(_clean_df)
    exp.export_summary_csv(_clean_df, _summary)
    exp.export_monthly_csv(_clean_df)


def handle_export_excel():
    if _need_clean(): return
    if not _summary:
        print("\n  ℹ   Generating summary first …")
        _summary = ana.generate_summary_report(_clean_df)
    exp.export_excel(_clean_df, _summary)


# ── Main loop ─────────────────────────────────────────────────────────────────

HANDLERS = {
    "1":  handle_load,
    "2":  handle_preview,
    "3":  handle_clean,
    "4":  handle_temperature,
    "5":  handle_rainfall,
    "6":  handle_humidity,
    "7":  handle_wind,
    "8":  handle_conditions,
    "9":  handle_charts,
    "10": handle_report,
    "11": handle_export_csv,
    "12": handle_export_excel,
}


def main():
    _banner()

    # Auto-generate dataset if missing
    if not os.path.exists(DATASET):
        print(f"  ℹ   '{DATASET}' not found – generating sample dataset …\n")
        import generate_dataset
        generate_dataset.main()

    while True:
        print(MENU)
        choice = _prompt()

        if choice == "0":
            print("\n  👋  Goodbye! Happy Analysing.\n")
            break
        elif choice in HANDLERS:
            try:
                HANDLERS[choice]()
            except Exception as e:
                print(f"\n  ❌  An error occurred: {e}")
        else:
            print("\n  ⚠   Invalid choice. Please enter a number from the menu.")

    input("\n  Press Enter to exit …")


if __name__ == "__main__":
    main()
