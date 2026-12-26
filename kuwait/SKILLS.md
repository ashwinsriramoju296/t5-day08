# Thinking skills applied

1. Threshold-first design: set the alert level before reading data, so the detector stays honest.
2. Fill-value awareness: skip NASA POWER -999 fill values instead of treating them as readings.
3. Latest-valid selection: use the most recent valid day, not the last row, for the alert decision.
4. Offline determinism: detector runs on CPU with no network, reading only the saved raw file.
5. Margin reporting: always print value, threshold and margin so a human can audit the call.
