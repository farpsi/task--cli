"""Тесты фабрик-замыканий."""
import pytest

from src.timeseries.factories import (
    create_date_range_filter,
    create_value_threshold_filter,
    create_moving_average,
    create_pipeline,
)


DATA = [
    {"date": "2026-12-01", "value": 20.5},
    {"date": "2026-12-02", "value": 22.0},
    {"date": "2026-12-03", "value": 19.8},
    {"date": "2026-12-04", "value": 21.3},
    {"date": "2026-12-05", "value": 23.1},
]


def test_date_range_filter_keeps_matching():
    f = create_date_range_filter("2026-12-02", "2026-12-04")
    result = f(DATA)
    assert [r["date"] for r in result] == [
        "2026-12-02", "2026-12-03", "2026-12-04"
    ]


def test_date_range_filter_no_match():
    f = create_date_range_filter("2027-01-01", "2027-01-02")
    assert f(DATA) == []


def test_value_threshold_filter():
    f = create_value_threshold_filter(21.0)
    result = f(DATA)
    assert all(r["value"] >= 21.0 for r in result)
    assert len(result) == 3


def test_value_threshold_filter_no_match():
    f = create_value_threshold_filter(100.0)
    assert f(DATA) == []


def test_moving_average_basic():
    f = create_moving_average(3)
    result = f(DATA[:3])
    assert [r["moving_average"] for r in result] == [20.5, 21.25, 20.767]


def test_moving_average_window_larger_than_data():
    f = create_moving_average(10)
    result = f(DATA[:3])
    assert len(result) == 3
    assert result[0]["moving_average"] == 20.5
    assert result[-1]["moving_average"] == round((20.5 + 22.0 + 19.8) / 3, 3)


def test_moving_average_invalid_window():
    with pytest.raises(ValueError):
        create_moving_average(0)


def test_pipeline_combines():
    combined = create_pipeline([
        create_date_range_filter("2026-12-02", "2026-12-05"),
        create_value_threshold_filter(21.0),
    ])
    result = combined(DATA)
    assert [r["date"] for r in result] == ["2026-12-02", "2026-12-04", "2026-12-05"]


def test_pipeline_empty_transforms():
    combined = create_pipeline([])
    assert combined(DATA) == DATA