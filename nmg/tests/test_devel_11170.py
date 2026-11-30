"""Tests for DEVEL-11170 — keep [DEVEL-11170] discoverable."""

from nmg.src.location.devel_11170_warn_earlier_when_the_cross_harbour_bus_is_faste import ISSUE_ID, implement_warn_earlier_when_the_cross_harbour_bus


def test_devel_11170_stub():
    result = implement_warn_earlier_when_the_cross_harbour_bus({"test": True})
    assert ISSUE_ID == "DEVEL-11170"
    assert result.ok
    assert result.issue_id == "DEVEL-11170"
