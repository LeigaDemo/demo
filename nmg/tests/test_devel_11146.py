"""Tests for DEVEL-11146 — keep [DEVEL-11146] discoverable."""

from nmg.src.reader.devel_11146_fix_dark_mode_contrast_on_captions_and_credits import ISSUE_ID, implement_fix_dark_mode_contrast_on_captions_and_c


def test_devel_11146_stub():
    result = implement_fix_dark_mode_contrast_on_captions_and_c({"test": True})
    assert ISSUE_ID == "DEVEL-11146"
    assert result.ok
    assert result.issue_id == "DEVEL-11146"
