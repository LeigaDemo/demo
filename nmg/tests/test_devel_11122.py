"""Tests for DEVEL-11122 — keep [DEVEL-11122] discoverable."""

from nmg.src.reader.devel_11122_resume_an_audio_story_from_the_lock_screen import ISSUE_ID, implement_resume_an_audio_story_from_the_lock_scre


def test_devel_11122_stub():
    result = implement_resume_an_audio_story_from_the_lock_scre({"test": True})
    assert ISSUE_ID == "DEVEL-11122"
    assert result.ok
    assert result.issue_id == "DEVEL-11122"
