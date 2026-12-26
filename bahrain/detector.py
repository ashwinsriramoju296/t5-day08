"""Bahrain observation detector: NOAA SWPC planetary K index.

Reads the saved raw NOAA SWPC file and prints alert or no alert.
No network at run time.
"""
import json
import os

RAW_PATH = os.path.join(os.path.dirname(__file__), "data", "raw_noaa_kp_bh.json")
RESULTS_PATH = os.path.join(os.path.dirname(__file__), "results.json")

THRESHOLD = 5.0  # Kp index: alert if Kp >= this (geomagnetic storm)


def latest_reading(rows):
    if not rows:
        return None, None
    rows_sorted = sorted(rows, key=lambda r: r["time_tag"])
    last = rows_sorted[-1]
    return last["time_tag"], float(last["Kp"])


def evaluate(value, threshold):
    alert = value >= threshold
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
    time_tag, value = latest_reading(raw)
    result = evaluate(value, THRESHOLD)
    result["time_tag"] = time_tag
    result["unit"] = "Kp index"
    result["source"] = "NOAA SWPC"
    result["location"] = "Bahrain (assigned global space weather)"
    result["reading_type"] = "planetary K index"
    result["fetched_at"] = "2026-12-26T04:38:11Z"

    status = "ALERT" if result["alert"] else "NO ALERT"
    print(f"{status}: planetary Kp {value} at {time_tag}")
    print(f"  value={value} threshold={THRESHOLD} margin={result['margin']}")

    with open(RESULTS_PATH, "w") as f:
        json.dump(result, f, indent=2)
    return result


if __name__ == "__main__":
    main()
