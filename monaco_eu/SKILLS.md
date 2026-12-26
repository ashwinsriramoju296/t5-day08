# Thinking skills applied

1. Health-based threshold: use the WHO 25 ug/m3 PM2.5 level as the alert cutoff.
2. Null-safe parsing: skip null hourly values instead of crashing the detector.
3. Latest-valid selection: use the most recent valid hour for the alert decision.
4. Offline determinism: detector runs on CPU with no network, reading only the saved raw file.
5. Margin reporting: always print value, threshold and margin so a human can audit the call.
