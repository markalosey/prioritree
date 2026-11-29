# Copyright (C) 2026 Mark Losey. All rights reserved.
"""The refusal-record unit's tests — the five arcs (refusal-record-brief §4).

Purpose: pin the record's three laws and two reads — the write+oracle arc
(one construction, one line, the intrinsic five alone), the degrade arc
(the unwritable home never masks the teaching form), the flock arc (the
concurrent appends never tear a line), the count arc (the class counts
exact), the pointer arc (None on empty, then the earliest line's cure).
Refuses when: never — the arcs assert, never gate.
Re-run: deterministic — the constructions bind at the tmp home (the conftest
redirect); no wall clock asserted (the timestamp a non-empty string); the
flock arc's interleave machine-nondeterministic, its 50-lines-complete
invariant deterministic.
Touches: nothing — every write lands at the redirected tmp home (the
conftest's autouse fixture); the real home never touched.
Provenance: refusal-record-brief §4, packet synthesize/refusal-record, route
prioritree-error-teaching, 2026-11-29 session; the design synthesis §6
(reports/synthesize/error-design.md — the three laws, the field ruling).
"""

import json
from pathlib import Path
from threading import Barrier, Thread

import pytest

from prioritree.key_verify import KeyVerifyError
from prioritree.refusal_record import count_by_class, first_repair
from prioritree.registry import RegistryRefusedError
from prioritree.votes import VotesRefusedError


def test_write_arc_one_line_intrinsic_five(request: pytest.FixtureRequest) -> None:
    """One construction lands exactly one line — the intrinsic five, nothing else."""
    home: Path = request.getfixturevalue("_refusal_record_home")
    RegistryRefusedError(expected="e", found="f", next_action="n")
    lines = home.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1
    entry: dict[str, object] = json.loads(lines[0])
    assert set(entry) == {"timestamp", "class", "expected", "found", "next_action"}
    assert entry["class"] == "RegistryRefusedError"
    assert entry["expected"] == "e"
    assert entry["found"] == "f"
    assert entry["next_action"] == "n"
    assert isinstance(entry["timestamp"], str)
    assert entry["timestamp"]


def test_degrade_arc_unwritable_home_still_constructs(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """An unwritable home (a file at the parent) — the construction still succeeds, the teaching form intact."""
    blocker = tmp_path / "blocker"
    blocker.write_text("x")
    monkeypatch.setattr("prioritree.refusal_record._resolved_home", blocker / "refusals.jsonl")
    refusal = KeyVerifyError(expected="e", found="f", next_action="n")
    assert refusal.expected == "e"
    assert refusal.next_action == "n"
    assert str(refusal).startswith("refused —")


def test_flock_arc_concurrent_appends_never_tear(request: pytest.FixtureRequest) -> None:
    """Two threads with 25 constructions each through a Barrier → 50 complete parseable lines."""
    home: Path = request.getfixturevalue("_refusal_record_home")
    barrier = Barrier(2)

    def _construct_25() -> None:
        """Construct 25 refusals after the release — one writer's share."""
        barrier.wait()
        for _ in range(25):
            VotesRefusedError(expected="e", found="f", next_action="n")

    threads = [Thread(target=_construct_25) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    lines = home.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 50
    for raw in lines:
        assert isinstance(json.loads(raw), dict)


def test_count_arc_exact_dict() -> None:
    """Three constructions across two classes → the count dict exact."""
    RegistryRefusedError(expected="e", found="f", next_action="n")
    VotesRefusedError(expected="e", found="f", next_action="n")
    VotesRefusedError(expected="e", found="f", next_action="n")
    assert count_by_class() == {"RegistryRefusedError": 1, "VotesRefusedError": 2}


def test_pointer_arc_none_then_first() -> None:
    """first_repair is None on the empty record, then the earliest line's next_action."""
    assert first_repair() is None
    KeyVerifyError(expected="e", found="f", next_action="the first cure")
    VotesRefusedError(expected="e", found="f", next_action="the second cure")
    assert first_repair() == "the first cure"
