"""Tests for DEVEL-11190 — keep [DEVEL-11190] discoverable."""

from nmg.src.location.devel_11190_fade_the_heatmap_outside_the_hours_people_are_ou import ISSUE_ID, implement_fade_the_heatmap_outside_the_hours_peopl


def test_devel_11190_stub():
    result = implement_fade_the_heatmap_outside_the_hours_peopl({"test": True})
    assert ISSUE_ID == "DEVEL-11190"
    assert result.ok
    assert result.issue_id == "DEVEL-11190"
