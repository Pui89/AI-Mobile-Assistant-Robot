import json
import sys

from pui89_water_resilience import check


def _write_config(path, temperature_limit_c):
    path.write_text(json.dumps({
        "schema_version": "1.0",
        "project": "PUI89 AI NOMAD",
        "exposure": "Software-only test fixture",
        "sensors": ["enclosure_leak_sensor"],
        "temperature_limit_c": temperature_limit_c,
        "physical_validation": "NOT_PERFORMED",
    }), encoding="utf-8")


def test_null_thermal_limit_is_reported_as_not_run(tmp_path, monkeypatch, capsys):
    config_path = tmp_path / "water_resilience.json"
    report_path = tmp_path / "report.json"
    _write_config(config_path, None)
    monkeypatch.setattr(check, "CONFIG", config_path)
    monkeypatch.setattr(sys, "argv", ["check.py", "--report", str(report_path)])

    assert check.main() == 0
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["status"] == "PASS_WITH_LIMITATION"
    assert report["checks_passed"] == 3
    assert report["checks_total"] == 3
    assert report["scenarios_not_run"][0]["scenario"] == "over_temperature"
    assert report["physical_validation"] == "NOT_PERFORMED"
    assert "PASS_WITH_LIMITATION" in capsys.readouterr().out


def test_positive_thermal_limit_runs_four_software_scenarios(tmp_path, monkeypatch):
    config_path = tmp_path / "water_resilience.json"
    report_path = tmp_path / "report.json"
    _write_config(config_path, 60)
    monkeypatch.setattr(check, "CONFIG", config_path)
    monkeypatch.setattr(sys, "argv", ["check.py", "--report", str(report_path)])

    assert check.main() == 0
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["status"] == "PASS"
    assert report["checks_passed"] == 4
    assert report["checks_total"] == 4
    assert report["scenarios_not_run"] == []


def test_non_positive_thermal_limit_is_rejected(tmp_path, monkeypatch):
    config_path = tmp_path / "water_resilience.json"
    _write_config(config_path, 0)
    monkeypatch.setattr(check, "CONFIG", config_path)
    monkeypatch.setattr(sys, "argv", ["check.py"])

    assert check.main() == 2
