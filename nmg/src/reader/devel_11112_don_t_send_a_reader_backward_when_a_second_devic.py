"""DEVEL-11112: Don’t send a reader backward when a second device syncs

Leiga Sprint 2612 · Developer Center
Type: Story (feature)
Status at codegen: In Product Design
Assignee: Queenie (QA)
Epic: Mobile Apps - Reader Engagement
Domain: reader

Synced to Leiga via commit/PR messages containing [DEVEL-11112].
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

ISSUE_ID = "DEVEL-11112"
ISSUE_NUMERIC_ID = 220054540
SUMMARY = '[NMG] Don’t send a reader backward when a second device syncs'
DOMAIN = 'reader'


@dataclass
class WorkResult:
    issue_id: str
    ok: bool
    detail: str
    metrics: dict[str, Any]


def implement_don_t_send_a_reader_backward_when_a_seco(payload: dict[str, Any] | None = None) -> WorkResult:
    """Stub implementation for DEVEL-11112.

    Real product code would live in the NMG apps; this module exists so
    GitHub history for [DEVEL-11112] is visible inside Leiga Plug-ins.
    """
    payload = payload or {}
    return WorkResult(
        issue_id=ISSUE_ID,
        ok=True,
        detail="Applied feature stub for Don’t send a reader backward when a second device syncs",
        metrics={
            "domain": DOMAIN,
            "priority": 'Medium',
            "estimate_point": 5,
            "input_keys": sorted(payload.keys()),
        },
    )


def smoke() -> None:
    result = implement_don_t_send_a_reader_backward_when_a_seco({"source": "leiga-github-sync"})
    assert result.ok, result
    assert result.issue_id == ISSUE_ID
    print(f"{ISSUE_ID} smoke ok · {result.detail}")


if __name__ == "__main__":
    smoke()
