"""DEVEL-11122: Resume an audio story from the lock screen

Leiga Sprint 2612 · Developer Center
Type: Story (feature)
Status at codegen: In UI Design
Assignee: Queenie (QA)
Epic: Mobile Apps - Reader Engagement
Domain: reader

Synced to Leiga via commit/PR messages containing [DEVEL-11122].
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

ISSUE_ID = "DEVEL-11122"
ISSUE_NUMERIC_ID = 220054669
SUMMARY = '[NMG] Resume an audio story from the lock screen'
DOMAIN = 'reader'


@dataclass
class WorkResult:
    issue_id: str
    ok: bool
    detail: str
    metrics: dict[str, Any]


def implement_resume_an_audio_story_from_the_lock_scre(payload: dict[str, Any] | None = None) -> WorkResult:
    """Stub implementation for DEVEL-11122.

    Real product code would live in the NMG apps; this module exists so
    GitHub history for [DEVEL-11122] is visible inside Leiga Plug-ins.
    """
    payload = payload or {}
    return WorkResult(
        issue_id=ISSUE_ID,
        ok=True,
        detail="Applied feature stub for Resume an audio story from the lock screen",
        metrics={
            "domain": DOMAIN,
            "priority": 'Highest',
            "estimate_point": 5,
            "input_keys": sorted(payload.keys()),
        },
    )


def smoke() -> None:
    result = implement_resume_an_audio_story_from_the_lock_scre({"source": "leiga-github-sync"})
    assert result.ok, result
    assert result.issue_id == ISSUE_ID
    print(f"{ISSUE_ID} smoke ok · {result.detail}")


if __name__ == "__main__":
    smoke()
