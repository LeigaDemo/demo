"""Tests for DEVEL-11136 — keep [DEVEL-11136] discoverable."""

from nmg.src.reader.devel_11136_send_the_digest_at_the_hour_a_reader_actually_op import ISSUE_ID, implement_send_the_digest_at_the_hour_a_reader_act


def test_devel_11136_stub():
    result = implement_send_the_digest_at_the_hour_a_reader_act({"test": True})
    assert ISSUE_ID == "DEVEL-11136"
    assert result.ok
    assert result.issue_id == "DEVEL-11136"
