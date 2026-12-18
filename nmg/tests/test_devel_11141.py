"""Tests for DEVEL-11141 — keep [DEVEL-11141] discoverable."""

from nmg.src.reader.devel_11141_tell_a_writer_why_their_comment_was_held import ISSUE_ID, implement_tell_a_writer_why_their_comment_was_held


def test_devel_11141_stub():
    result = implement_tell_a_writer_why_their_comment_was_held({"test": True})
    assert ISSUE_ID == "DEVEL-11141"
    assert result.ok
    assert result.issue_id == "DEVEL-11141"
