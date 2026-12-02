"""DEVEL-11107: Apply the saved type size before the first story paints

Leiga Sprint 2612 · Developer Center
Type: Story (feature)
Status at codegen: In Product Design
Assignee: Evelyn (Dev)
Epic: Mobile Apps - Reader Engagement
Domain: reader

Synced to Leiga via commit/PR messages containing [DEVEL-11107].
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

ISSUE_ID = "DEVEL-11107"
ISSUE_NUMERIC_ID = 220054452
SUMMARY = '[NMG] Apply the saved type size before the first story paints'
DOMAIN = 'reader'


@dataclass
class WorkResult:
    issue_id: str
    ok: bool
    detail: str
    metrics: dict[str, Any]


def implement_apply_the_saved_type_size_before_the_fir(payload: dict[str, Any] | None = None) -> WorkResult:
    """Stub implementation for DEVEL-11107.

    Real product code would live in the NMG apps; this module exists so
    GitHub history for [DEVEL-11107] is visible inside Leiga Plug-ins.
    """
    payload = payload or {}
    return WorkResult(
        issue_id=ISSUE_ID,
        ok=True,
        detail="Applied feature stub for Apply the saved type size before the first story paints",
        metrics={
            "domain": DOMAIN,
            "priority": 'High',
            "estimate_point": 8,
            "input_keys": sorted(payload.keys()),
        },
    )


def smoke() -> None:
    result = implement_apply_the_saved_type_size_before_the_fir({"source": "leiga-github-sync"})
    assert result.ok, result
    assert result.issue_id == ISSUE_ID
    print(f"{ISSUE_ID} smoke ok · {result.detail}")


if __name__ == "__main__":
    smoke()
