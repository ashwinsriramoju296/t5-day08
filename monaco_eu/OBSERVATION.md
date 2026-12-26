# Observation: Monaco air quality

Market: Monaco/EU. Primary industry: Resorts. Fused industries: Hotel, Production Houses.

## What is watched
Hourly PM2.5 (ug/m3) at Monaco (43.7384 N, 7.4246 E) from Open-Meteo air quality.

## Sensor / feed
Open-Meteo air-quality API, hourly pm2_5, past 3 days + 1 forecast day. Raw file: data/raw_openmeteo_aq_mc.json. Pull time 2026-12-26T04:38:11Z.

## Threshold that raises an alert
PM2.5 above 25.0 ug/m3.

## Alert text a human would read
"ALERT: PM2.5 30.0 ug/m3 at <time>" when PM2.5 exceeds 25.0.

## Decision the alert triggers
Move outdoor guest activities indoors; advise vulnerable guests.

## Owner of that decision
Resort operations manager, Monaco.

## Observed value
9.7 ug/m3 at 2026-12-26T23:00. Margin -15.3. No alert.
