"""Tests for DEVEL-11112 — keep [DEVEL-11112] discoverable."""

from nmg.src.reader.devel_11112_don_t_send_a_reader_backward_when_a_second_devic import ISSUE_ID, implement_don_t_send_a_reader_backward_when_a_seco


def test_devel_11112_stub():
    result = implement_don_t_send_a_reader_backward_when_a_seco({"test": True})
    assert ISSUE_ID == "DEVEL-11112"
    assert result.ok
    assert result.issue_id == "DEVEL-11112"
