# monaco_eu report

```
============================= test session starts ==============================
platform linux -- Python 3.12.3, pytest-9.2.0, pluggy-1.7.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /workspace/chats/712e6d191ca6dd9671e01740
collecting ... collected 7 items

monaco_eu/tests/test_mc.py::test_latest_valid_pm25_picks_last PASSED     [ 14%]
monaco_eu/tests/test_mc.py::test_latest_valid_pm25_skips_none PASSED     [ 28%]
monaco_eu/tests/test_mc.py::test_evaluate_no_alert PASSED                [ 42%]
monaco_eu/tests/test_mc.py::test_evaluate_alert PASSED                   [ 57%]
monaco_eu/tests/test_mc.py::test_evaluate_boundary_equal PASSED          [ 71%]
monaco_eu/tests/test_mc.py::test_main_runs_and_writes_results PASSED     [ 85%]
monaco_eu/tests/test_mc.py::test_main_value_matches_raw PASSED           [100%]

============================== 7 passed in 0.03s ===============================

```

Headline: NO ALERT, PM2.5 9.7 ug/m3, threshold 25.0, margin -15.3.
