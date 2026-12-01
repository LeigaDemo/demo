"""Tests for DEVEL-11210 — keep [DEVEL-11210] discoverable."""

from nmg.src.subscription.devel_11210_retry_a_corporate_card_the_next_business_morning import ISSUE_ID, implement_retry_a_corporate_card_the_next_business


def test_devel_11210_stub():
    result = implement_retry_a_corporate_card_the_next_business({"test": True})
    assert ISSUE_ID == "DEVEL-11210"
    assert result.ok
    assert result.issue_id == "DEVEL-11210"
