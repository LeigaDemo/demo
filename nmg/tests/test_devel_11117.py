"""Tests for DEVEL-11117 — keep [DEVEL-11117] discoverable."""

from nmg.src.reader.devel_11117_merge_bookmark_folders_edited_on_two_devices import ISSUE_ID, implement_merge_bookmark_folders_edited_on_two_dev


def test_devel_11117_stub():
    result = implement_merge_bookmark_folders_edited_on_two_dev({"test": True})
    assert ISSUE_ID == "DEVEL-11117"
    assert result.ok
    assert result.issue_id == "DEVEL-11117"
