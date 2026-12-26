# Thinking skills applied

1. Global-to-local assignment: assign a global space-weather feed to Bahrain operations with a clear owner.
2. Storm-threshold discipline: use the standard Kp 5.0 storm level rather than an invented cutoff.
3. Last-reading selection: sort by time_tag and take the latest 3-hourly value.
4. Offline determinism: detector runs on CPU with no network, reading only the saved raw file.
5. Margin reporting: always print value, threshold and margin so a human can audit the call.
