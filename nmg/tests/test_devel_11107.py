"""Tests for DEVEL-11107 — keep [DEVEL-11107] discoverable."""

from nmg.src.reader.devel_11107_apply_the_saved_type_size_before_the_first_story import ISSUE_ID, implement_apply_the_saved_type_size_before_the_fir


def test_devel_11107_stub():
    result = implement_apply_the_saved_type_size_before_the_fir({"test": True})
    assert ISSUE_ID == "DEVEL-11107"
    assert result.ok
    assert result.issue_id == "DEVEL-11107"
