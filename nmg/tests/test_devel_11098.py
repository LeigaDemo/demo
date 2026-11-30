"""Tests for DEVEL-11098 — keep [DEVEL-11098] discoverable."""

from nmg.src.reader.devel_11098_finish_the_offline_queue_before_opening_a_new_st import ISSUE_ID, implement_finish_the_offline_queue_before_opening


def test_devel_11098_stub():
    result = implement_finish_the_offline_queue_before_opening({"test": True})
    assert ISSUE_ID == "DEVEL-11098"
    assert result.ok
    assert result.issue_id == "DEVEL-11098"
