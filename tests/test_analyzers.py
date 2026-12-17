"""Тесты класса TimeSeries."""
import json
import pytest

from src.timeseries import TimeSeries


DATA = [
    {"date": "2026-12-01", "value": 20.5},
    {"date": "2026-12-02", "value": 22.0},
    {"date": "2026-12-03", "value": 19.8},
]


def test_len():
    series = TimeSeries.from_records(DATA)
    assert len(series) == 3


def test_str():
    series = TimeSeries.from_records(DATA)
    assert "3" in str(series)


def test_getitem():
    series = TimeSeries.from_records(DATA)
    assert series[0]["value"] == 20.5


def test_iter():
    series = TimeSeries.from_records(DATA)
    values = [item["value"] for item in series]
    assert values == [20.5, 22.0, 19.8]


def test_call():
    series = TimeSeries(DATA)
    new_records = [{"date": "2026-12-10", "value": 10.0}]
    returned = series(new_records)
    assert returned is series
    assert len(series) == 1


def test_from_records():
    series = TimeSeries.from_records(DATA)
    assert len(series) == 3


def test_from_json(tmp_path):
    file = tmp_path / "data.json"
    file.write_text(json.dumps(DATA), encoding="utf-8")
    series = TimeSeries.from_json(file)
    assert len(series) == 3
    assert series[0]["value"] == 20.5


def test_from_json_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        TimeSeries.from_json(tmp_path / "missing.json")


def test_analyze():
    series = TimeSeries.from_records(DATA)
    result = series.analyze()
    assert result["count"] == 3
    assert result["min"] == 19.8
    assert result["max"] == 22.0
    assert result["trend"] == "down"


def test_analyze_empty_raises():
    series = TimeSeries([])
    with pytest.raises(ValueError):
        series.analyze()


def test_group_by_month():
    series = TimeSeries.from_records([
        {"date": "2026-12-01", "value": 20.0},
        {"date": "2026-12-02", "value": 22.0},
        {"date": "2027-01-01", "value": 10.0},
    ])
    result = series.group_by_month()
    assert set(result.keys()) == {"2026-12", "2027-01"}
    assert result["2026-12"]["count"] == 2
    assert result["2026-12"]["mean"] == 21.0
    assert result["2027-01"]["count"] == 1

def test_from_csv(tmp_path):
    file = tmp_path / "data.csv"
    file.write_text("date,value\n2026-12-01,20.5\n2026-12-02,22.0\n", encoding="utf-8")
    series = TimeSeries.from_csv(file)
    assert len(series) == 2
    assert series[0]["value"] == 20.5


def test_from_csv_empty(tmp_path):
    file = tmp_path / "empty.csv"
    file.write_text("date,value\n", encoding="utf-8")
    with pytest.raises(ValueError):
        TimeSeries.from_csv(file)


def test_from_csv_invalid_columns(tmp_path):
    file = tmp_path / "bad.csv"
    file.write_text("day,temp\n2026-12-01,20.5\n", encoding="utf-8")
    with pytest.raises(ValueError):
        TimeSeries.from_csv(file)