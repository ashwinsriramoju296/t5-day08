# Observation: Bahrain space weather

Market: Bahrain. Primary industry: Aerospace. Fused industries: Satellite Communications, Defence Electronics.

## What is watched
Planetary K index (geomagnetic activity) from NOAA SWPC, assigned to Bahrain operations.

## Sensor / feed
NOAA SWPC products/noaa-planetary-k-index.json (3-hourly). Raw file: data/raw_noaa_kp_bh.json. Pull time 2026-12-26T04:38:11Z.

## Threshold that raises an alert
Kp >= 5.0 (geomagnetic storm).

## Alert text a human would read
"ALERT: planetary Kp 6.0 at <time>" when Kp reaches 5.0 or above.

## Decision the alert triggers
Suspend RF-sensitive and satellite uplink work; switch to hardened comms.

## Owner of that decision
Communications duty officer, Bahrain.

## Observed value
1.0 Kp at 2026-12-26T00:00:00. Margin -4.0. No alert.
