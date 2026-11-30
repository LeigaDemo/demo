"""DEVEL-11170: Warn earlier when the cross-harbour bus is faster

Leiga Sprint 2612 · Developer Center
Type: Story (feature)
Status at codegen: In Product Design
Assignee: Queenie (QA)
Epic: Location-Based Service - Local Discovery
Domain: location

Synced to Leiga via commit/PR messages containing [DEVEL-11170].
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

ISSUE_ID = "DEVEL-11170"
ISSUE_NUMERIC_ID = 220075233
SUMMARY = '[NMG] Warn earlier when the cross-harbour bus is faster'
DOMAIN = 'location'


@dataclass
class WorkResult:
    issue_id: str
    ok: bool
    detail: str
    metrics: dict[str, Any]


def implement_warn_earlier_when_the_cross_harbour_bus(payload: dict[str, Any] | None = None) -> WorkResult:
    """Stub implementation for DEVEL-11170.

    Real product code would live in the NMG apps; this module exists so
    GitHub history for [DEVEL-11170] is visible inside Leiga Plug-ins.
    """
    payload = payload or {}
    return WorkResult(
        issue_id=ISSUE_ID,
        ok=True,
        detail="Applied feature stub for Warn earlier when the cross-harbour bus is faster",
        metrics={
            "domain": DOMAIN,
            "priority": 'Highest',
            "estimate_point": 5,
            "input_keys": sorted(payload.keys()),
        },
    )


def smoke() -> None:
    result = implement_warn_earlier_when_the_cross_harbour_bus({"source": "leiga-github-sync"})
    assert result.ok, result
    assert result.issue_id == ISSUE_ID
    print(f"{ISSUE_ID} smoke ok · {result.detail}")


if __name__ == "__main__":
    smoke()
