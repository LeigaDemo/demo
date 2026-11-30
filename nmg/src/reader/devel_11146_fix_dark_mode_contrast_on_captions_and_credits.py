"""DEVEL-11146: Fix dark-mode contrast on captions and credits

Leiga Sprint 2612 · Developer Center
Type: Story (feature)
Status at codegen: In UI Design
Assignee: Lucas (R&D)
Epic: Mobile Apps - Reader Engagement
Domain: reader

Synced to Leiga via commit/PR messages containing [DEVEL-11146].
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

ISSUE_ID = "DEVEL-11146"
ISSUE_NUMERIC_ID = 220054967
SUMMARY = '[NMG] Fix dark-mode contrast on captions and credits'
DOMAIN = 'reader'


@dataclass
class WorkResult:
    issue_id: str
    ok: bool
    detail: str
    metrics: dict[str, Any]


def implement_fix_dark_mode_contrast_on_captions_and_c(payload: dict[str, Any] | None = None) -> WorkResult:
    """Stub implementation for DEVEL-11146.

    Real product code would live in the NMG apps; this module exists so
    GitHub history for [DEVEL-11146] is visible inside Leiga Plug-ins.
    """
    payload = payload or {}
    return WorkResult(
        issue_id=ISSUE_ID,
        ok=True,
        detail="Applied feature stub for Fix dark-mode contrast on captions and credits",
        metrics={
            "domain": DOMAIN,
            "priority": 'Highest',
            "estimate_point": 5,
            "input_keys": sorted(payload.keys()),
        },
    )


def smoke() -> None:
    result = implement_fix_dark_mode_contrast_on_captions_and_c({"source": "leiga-github-sync"})
    assert result.ok, result
    assert result.issue_id == ISSUE_ID
    print(f"{ISSUE_ID} smoke ok · {result.detail}")


if __name__ == "__main__":
    smoke()
