"""Monaco/EU observation detector: Open-Meteo PM2.5 air quality.

Reads the saved raw Open-Meteo file and prints alert or no alert.
No network at run time.
"""
import json
import os

RAW_PATH = os.path.join(os.path.dirname(__file__), "data", "raw_openmeteo_aq_mc.json")
RESULTS_PATH = os.path.join(os.path.dirname(__file__), "results.json")

THRESHOLD = 25.0  # ug/m3 PM2.5: alert if observed value above this


def latest_valid_pm25(raw):
    h = raw["hourly"]
    times = h["time"]
    vals = h["pm2_5"]
    pairs = [(t, v) for t, v in zip(times, vals) if v is not None]
    if not pairs:
        return None, None
    pairs.sort(key=lambda x: x[0])
    return pairs[-1]


def evaluate(value, threshold):
    alert = value > threshold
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
    time_tag, value = latest_valid_pm25(raw)
    result = evaluate(value, THRESHOLD)
    result["time_tag"] = time_tag
    result["unit"] = "ug/m3 PM2.5"
    result["source"] = "Open-Meteo air quality"
    result["location"] = "Monaco (43.7384N, 7.4246E)"
    result["reading_type"] = "PM2.5"
    result["fetched_at"] = "2026-12-26T04:38:11Z"

    status = "ALERT" if result["alert"] else "NO ALERT"
    print(f"{status}: PM2.5 {value} ug/m3 at {time_tag}")
    print(f"  value={value} threshold={THRESHOLD} margin={result['margin']}")

    with open(RESULTS_PATH, "w") as f:
        json.dump(result, f, indent=2)
    return result


if __name__ == "__main__":
    main()
