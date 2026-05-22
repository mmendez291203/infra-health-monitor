import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from monitor import get_metrics


def test_metrics_has_required_keys():
    m = get_metrics()
    for key in ("timestamp", "system", "cpu", "memory", "disk", "network"):
        assert key in m, f"Missing key: {key}"


def test_cpu_percent_in_valid_range():
    m = get_metrics()
    assert 0 <= m["cpu"]["percent"] <= 100


def test_memory_percent_in_valid_range():
    m = get_metrics()
    assert 0 <= m["memory"]["used_percent"] <= 100


def test_disk_used_not_exceed_total():
    m = get_metrics()
    assert m["disk"]["used_gb"] <= m["disk"]["total_gb"]


def test_memory_used_not_exceed_total():
    m = get_metrics()
    assert m["memory"]["used_gb"] <= m["memory"]["total_gb"]


def test_timestamp_is_string():
    m = get_metrics()
    assert isinstance(m["timestamp"], str)
    assert "T" in m["timestamp"]  # ISO 8601 format
