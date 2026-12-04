"""DEVEL-11136: Send the digest at the hour a reader actually opens mail

Leiga Sprint 2612 · Developer Center
Type: Story (feature)
Status at codegen: In Product Design
Assignee: Queenie (QA)
Epic: Mobile Apps - Reader Engagement
Domain: reader

Synced to Leiga via commit/PR messages containing [DEVEL-11136].
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

ISSUE_ID = "DEVEL-11136"
ISSUE_NUMERIC_ID = 220054835
SUMMARY = '[NMG] Send the digest at the hour a reader actually opens mail'
DOMAIN = 'reader'


@dataclass
class WorkResult:
    issue_id: str
    ok: bool
    detail: str
    metrics: dict[str, Any]


def implement_send_the_digest_at_the_hour_a_reader_act(payload: dict[str, Any] | None = None) -> WorkResult:
    """Stub implementation for DEVEL-11136.

    Real product code would live in the NMG apps; this module exists so
    GitHub history for [DEVEL-11136] is visible inside Leiga Plug-ins.
    """
    payload = payload or {}
    return WorkResult(
        issue_id=ISSUE_ID,
        ok=True,
        detail="Applied feature stub for Send the digest at the hour a reader actually opens mail",
        metrics={
            "domain": DOMAIN,
            "priority": 'Medium',
            "estimate_point": 5,
            "input_keys": sorted(payload.keys()),
        },
    )


def smoke() -> None:
    result = implement_send_the_digest_at_the_hour_a_reader_act({"source": "leiga-github-sync"})
    assert result.ok, result
    assert result.issue_id == ISSUE_ID
    print(f"{ISSUE_ID} smoke ok · {result.detail}")


if __name__ == "__main__":
    smoke()
