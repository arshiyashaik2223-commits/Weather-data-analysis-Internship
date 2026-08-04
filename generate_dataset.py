"""
generate_dataset.py
Generates a realistic sample weather dataset for demonstration purposes.
Run this once to create weather_dataset.csv
"""

import csv
import random
from datetime import date, timedelta

# ── Configuration ────────────────────────────────────────────────────────────
START_DATE   = date(2025, 1, 1)
END_DATE     = date(2025, 12, 31)
LOCATIONS    = ["Bangalore", "Mumbai", "Delhi", "Chennai", "Hyderabad"]
CONDITIONS   = ["Sunny", "Cloudy", "Rainy", "Partly Cloudy", "Stormy", "Foggy"]
OUTPUT_FILE  = "weather_dataset.csv"

# Monthly temperature ranges (min, max) for Bangalore-like climate
MONTHLY_TEMP = {
    1:  (15, 27), 2:  (17, 29), 3:  (20, 33),
    4:  (22, 35), 5:  (22, 34), 6:  (19, 29),
    7:  (18, 27), 8:  (18, 27), 9:  (19, 28),
    10: (18, 27), 11: (16, 26), 12: (14, 25),
}

# Monthly rainfall probability
RAIN_PROB = {
    1: 0.05, 2: 0.05, 3: 0.08,
    4: 0.15, 5: 0.25, 6: 0.60,
    7: 0.70, 8: 0.65, 9: 0.55,
    10: 0.35, 11: 0.15, 12: 0.05,
}


def generate_row(record_date, location):
    month = record_date.month
    t_min, t_max = MONTHLY_TEMP[month]

    temperature  = round(random.uniform(t_min, t_max), 1)
    humidity     = random.randint(40, 95)
    rainfall     = round(random.uniform(0, 30), 1) if random.random() < RAIN_PROB[month] else 0.0
    wind_speed   = round(random.uniform(2, 25), 1)
    pressure     = random.randint(1005, 1020)

    if rainfall > 10:
        condition = random.choice(["Rainy", "Stormy"])
    elif rainfall > 0:
        condition = random.choice(["Rainy", "Cloudy", "Partly Cloudy"])
    elif temperature > 32:
        condition = random.choice(["Sunny", "Partly Cloudy"])
    else:
        condition = random.choice(CONDITIONS)

    return [
        record_date.strftime("%Y-%m-%d"),
        location,
        temperature,
        humidity,
        rainfall,
        wind_speed,
        pressure,
        condition,
    ]


def main():
    rows = []
    current = START_DATE
    while current <= END_DATE:
        for location in LOCATIONS:
            # Occasionally introduce missing values (~3 % of rows)
            row = generate_row(current, location)
            if random.random() < 0.03:
                row[random.randint(2, 6)] = ""   # blank out one numeric field
            rows.append(row)
        current += timedelta(days=1)

    # Sprinkle in a few duplicates to test cleaning
    for _ in range(10):
        rows.append(random.choice(rows))

    with open(OUTPUT_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Location", "Temperature", "Humidity",
                         "Rainfall", "Wind_Speed", "Pressure", "Weather_Condition"])
        writer.writerows(rows)

    print(f"Dataset generated → {OUTPUT_FILE}  ({len(rows)} rows)")


if __name__ == "__main__":
    main()
