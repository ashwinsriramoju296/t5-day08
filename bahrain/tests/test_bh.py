import importlib.util, os

MOD_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "detector.py")
spec = importlib.util.spec_from_file_location("bh_detector", MOD_PATH)
bh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bh)


def test_latest_reading_picks_last():
    rows = [{"time_tag": "2026-12-26T00:00:00", "Kp": 1.0}, {"time_tag": "2026-12-25T21:00:00", "Kp": 3.0}]
    t, v = bh.latest_reading(rows)
    assert t == "2026-12-26T00:00:00"
    assert v == 1.0


def test_evaluate_no_alert():
    r = bh.evaluate(1.0, 5.0)
    assert r["alert"] is False
    assert r["value"] == 1.0
    assert r["threshold"] == 5.0
    assert r["margin"] == -4.0


def test_evaluate_alert():
    r = bh.evaluate(6.0, 5.0)
    assert r["alert"] is True
    assert r["margin"] == 1.0


def test_evaluate_boundary_equal():
    r = bh.evaluate(5.0, 5.0)
    assert r["alert"] is True  # >= threshold triggers alert
    assert r["margin"] == 0.0


def test_main_runs_and_writes_results(tmp_path, monkeypatch):
    monkeypatch.setattr(bh, "RESULTS_PATH", str(tmp_path / "results.json"))
    res = bh.main()
    assert "alert" in res
    assert "value" in res
    assert "threshold" in res
    assert "margin" in res
    assert os.path.exists(tmp_path / "results.json")


def test_main_value_matches_raw():
    res = bh.main()
    assert res["value"] == 1.0
    assert res["alert"] is False