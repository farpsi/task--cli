"""Тесты Pipeline и декораторов."""
import logging

from src.timeseries import Pipeline
from src.timeseries.decorators import log_calls, measure_time


DATA = [
    {"date": "2026-12-01", "value": 20.5},
    {"date": "2026-12-02", "value": 22.0},
    {"date": "2026-12-03", "value": 19.8},
]


def test_pipeline_process():
    pipeline = Pipeline(DATA)
    result = pipeline.process(
        lambda xs: [x for x in xs if x["value"] > 20],
        lambda xs: [x for x in xs if x["value"] < 22],
    )
    assert len(result) == 1
    assert result[0]["date"] == "2026-12-01"


def test_pipeline_len():
    pipeline = Pipeline(DATA)
    assert len(pipeline) == 3


def test_pipeline_iter():
    pipeline = Pipeline(DATA)
    assert list(pipeline) == DATA


def test_pipeline_str():
    pipeline = Pipeline(DATA)
    assert "3" in str(pipeline)


def test_pipeline_call():
    pipeline = Pipeline()
    assert pipeline(DATA) is pipeline
    assert len(pipeline) == 3


def test_pipeline_process_no_transforms():
    pipeline = Pipeline(DATA)
    assert pipeline.process() == DATA


def test_count_calls_decorator():
    pipeline = Pipeline(DATA)
    initial = Pipeline.process.calls
    pipeline.process()
    assert Pipeline.process.calls == initial + 1


def test_measure_time_decorator(caplog):
    @measure_time
    def dummy():
        return 42

    with caplog.at_level(logging.INFO):
        result = dummy()

    assert result == 42
    assert any("dummy" in rec.message for rec in caplog.records)


def test_log_calls_decorator(caplog):
    @log_calls
    def dummy(x):
        return x * 2

    with caplog.at_level(logging.DEBUG):
        result = dummy(5)

    assert result == 10
    assert any("dummy" in rec.message for rec in caplog.records)