# Observation: Kuwait solar yield

Market: Kuwait. Primary industry: Renewable Energy. Fused industries: Earth Observation / GIS, Hydrology.

## What is watched
Daily all-sky surface shortwave solar radiation (ALLSKY_SFC_SW_DWN) and 2 m air temperature (T2M) at Kuwait City (29.376 N, 47.977 E).

## Sensor / feed
NASA POWER daily point API, community RE, parameters T2M and ALLSKY_SFC_SW_DWN. Raw file: data/raw_nasa_power_kw.json. Pull time 2026-12-26T04:38:11Z.

## Threshold that raises an alert
Solar radiation below 3.0 kWh/m2/day.

## Alert text a human would read
"ALERT: solar radiation 3.5909 kWh/m2/day on 20261221" (no alert at pull time; would read "ALERT: ..." when below 3.0).

## Decision the alert triggers
Re-schedule outdoor and solar-dependent work to days above the threshold; hold battery dispatch.

## Owner of that decision
Site energy manager, Kuwait.

## Observed value
3.5909 kWh/m2/day on 2026-12-21. Margin +0.5909. No alert.
