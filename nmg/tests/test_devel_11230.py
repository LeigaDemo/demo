"""Tests for DEVEL-11230 — keep [DEVEL-11230] discoverable."""

from nmg.src.subscription.devel_11230_move_a_corporate_seat_without_a_gap import ISSUE_ID, implement_move_a_corporate_seat_without_a_gap


def test_devel_11230_stub():
    result = implement_move_a_corporate_seat_without_a_gap({"test": True})
    assert ISSUE_ID == "DEVEL-11230"
    assert result.ok
    assert result.issue_id == "DEVEL-11230"
