# FFSYNC_SINCE moves where a source's first run starts. No Firefly needed: uv run --with pytest pytest tests/test_since.py

from datetime import date, timedelta

import pytest

from ffsync import server
from ffsync.engine import first_day


def test_default_is_thirty_days_back(monkeypatch):
    monkeypatch.delenv("FFSYNC_SINCE", raising=False)
    assert first_day() == date.today() - timedelta(days=30)


def test_empty_counts_as_unset(monkeypatch):
    monkeypatch.setenv("FFSYNC_SINCE", " ")
    assert first_day() == date.today() - timedelta(days=30)


def test_configured_date(monkeypatch):
    monkeypatch.setenv("FFSYNC_SINCE", "2026-01-01")
    assert first_day() == date(2026, 1, 1)


def test_bad_date_stops_startup_before_firefly(monkeypatch):
    for name in ("FFSYNC_ACCESS_TEAM", "FFSYNC_ACCESS_AUD", "FFSYNC_REQUIRE_ACCESS", "FIREFLY_URL"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FFSYNC_SINCE", "01.01.2026")
    with pytest.raises(SystemExit, match="FFSYNC_SINCE must be a date"):
        server.main()
