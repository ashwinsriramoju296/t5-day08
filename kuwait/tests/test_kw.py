import importlib.util, os, json

MOD_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "detector.py")
spec = importlib.util.spec_from_file_location("kw_detector", MOD_PATH)
kw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kw)


def test_latest_valid_skips_fill():
    series = {"20261220": 3.0, "20261221": -999.0}
    d, v = kw.latest_valid(series)
    assert d == "20261220"
    assert v == 3.0


def test_evaluate_no_alert():
    r = kw.evaluate(3.5909, 3.0)
    assert r["alert"] is False
    assert r["value"] == 3.5909
    assert r["threshold"] == 3.0
    assert r["margin"] == 0.5909


def test_evaluate_alert():
    r = kw.evaluate(2.0, 3.0)
    assert r["alert"] is True
    assert r["margin"] == -1.0


def test_evaluate_boundary_equal():
    r = kw.evaluate(3.0, 3.0)
    assert r["alert"] is False  # below threshold triggers; equal is not below
    assert r["margin"] == 0.0


def test_main_runs_and_writes_results(tmp_path, monkeypatch):
    # point results path to tmp by monkeypatching module constant
    monkeypatch.setattr(kw, "RESULTS_PATH", str(tmp_path / "results.json"))
    res = kw.main()
    assert "alert" in res
    assert "value" in res
    assert "threshold" in res
    assert "margin" in res
    assert os.path.exists(tmp_path / "results.json")


def test_main_value_matches_raw():
    res = kw.main()
    assert res["value"] == 3.5909
    assert res["alert"] is False