import importlib.util, os

MOD_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "detector.py")
spec = importlib.util.spec_from_file_location("mc_detector", MOD_PATH)
mc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mc)


def test_latest_valid_pm25_picks_last():
    raw = {"hourly": {"time": ["2026-12-26T22:00", "2026-12-26T23:00"], "pm2_5": [10.0, 9.7]}}
    t, v = mc.latest_valid_pm25(raw)
    assert t == "2026-12-26T23:00"
    assert v == 9.7


def test_latest_valid_pm25_skips_none():
    raw = {"hourly": {"time": ["2026-12-26T22:00", "2026-12-26T23:00"], "pm2_5": [10.0, None]}}
    t, v = mc.latest_valid_pm25(raw)
    assert t == "2026-12-26T22:00"
    assert v == 10.0


def test_evaluate_no_alert():
    r = mc.evaluate(9.7, 25.0)
    assert r["alert"] is False
    assert r["value"] == 9.7
    assert r["threshold"] == 25.0
    assert r["margin"] == -15.3


def test_evaluate_alert():
    r = mc.evaluate(30.0, 25.0)
    assert r["alert"] is True
    assert r["margin"] == 5.0


def test_evaluate_boundary_equal():
    r = mc.evaluate(25.0, 25.0)
    assert r["alert"] is False  # above threshold triggers; equal is not above
    assert r["margin"] == 0.0


def test_main_runs_and_writes_results(tmp_path, monkeypatch):
    monkeypatch.setattr(mc, "RESULTS_PATH", str(tmp_path / "results.json"))
    res = mc.main()
    assert "alert" in res
    assert "value" in res
    assert "threshold" in res
    assert "margin" in res
    assert os.path.exists(tmp_path / "results.json")


def test_main_value_matches_raw():
    res = mc.main()
    assert res["value"] == 9.7
    assert res["alert"] is False