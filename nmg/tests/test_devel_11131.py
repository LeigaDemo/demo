"""Tests for DEVEL-11131 — keep [DEVEL-11131] discoverable."""

from nmg.src.reader.devel_11131_hold_a_breaking_alert_that_lands_in_quiet_hours import ISSUE_ID, implement_hold_a_breaking_alert_that_lands_in_quie


def test_devel_11131_stub():
    result = implement_hold_a_breaking_alert_that_lands_in_quie({"test": True})
    assert ISSUE_ID == "DEVEL-11131"
    assert result.ok
    assert result.issue_id == "DEVEL-11131"
