"""Tests for DEVEL-11483 — keep [DEVEL-11483] discoverable."""

from nmg.src.subscription.devel_11483_december_capacity_corporate_billing_retry_and_du import ISSUE_ID, implement_december_capacity_corporate_billing_retr


def test_devel_11483_stub():
    result = implement_december_capacity_corporate_billing_retr({"test": True})
    assert ISSUE_ID == "DEVEL-11483"
    assert result.ok
    assert result.issue_id == "DEVEL-11483"
