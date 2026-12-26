"""Kuwait observation detector: NASA POWER solar radiation.

Reads the saved raw NASA POWER file and prints alert or no alert.
No network at run time.
"""
import json
import os
from datetime import datetime

RAW_PATH = os.path.join(os.path.dirname(__file__), "data", "raw_nasa_power_kw.json")
RESULTS_PATH = os.path.join(os.path.dirname(__file__), "results.json")

THRESHOLD = 3.0  # kWh/m2/day: alert if observed solar below this


def latest_valid(series):
    """Return (date, value) for the most recent day whose value is not the fill (-999)."""
    valid = [(d, v) for d, v in series.items() if v != -999.0]
    if not valid:
        return None, None
    valid.sort(key=lambda x: x[0])
    return valid[-1]


def evaluate(value, threshold):
    alert = value < threshold
    margin = value - threshold
    return {
        "alert": alert,
        "value": value,
        "threshold": threshold,
        "margin": round(margin, 4),
    }


def main():
    with open(RAW_PATH) as f:
        raw = json.load(f)
    series = raw["properties"]["parameter"]["ALLSKY_SFC_SW_DWN"]
    date, value = latest_valid(series)
    result = evaluate(value, THRESHOLD)
    result["date"] = date
    result["unit"] = "kWh/m2/day"
    result["source"] = "NASA POWER"
    result["location"] = "Kuwait (29.376N, 47.977E)"
    result["reading_type"] = "ALLSKY_SFC_SW_DWN"
    result["fetched_at"] = "2026-12-26T04:38:11Z"

    status = "ALERT" if result["alert"] else "NO ALERT"
    print(f"{status}: solar radiation {value} kWh/m2/day on {date}")
    print(f"  value={value} threshold={THRESHOLD} margin={result['margin']}")

    with open(RESULTS_PATH, "w") as f:
        json.dump(result, f, indent=2)
    return result


if __name__ == "__main__":
    main()
