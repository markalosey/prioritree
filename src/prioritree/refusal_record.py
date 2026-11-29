# Copyright (C) 2026 Mark Losey. All rights reserved.
"""refusal_record — the durable refusal record: every mint an event, the reads over the lines.

The refusal-record unit (refusal-record-brief §1, the design synthesis §6):
the write at the CONSTRUCTION seam — every refusal mint appends one flat
self-describing JSONL line (the intrinsic five: timestamp, class, expected,
found, next_action), the key_store school (sort_keys deterministic bytes, one
complete line + newline + flush per write). THE THREE LAWS: the degrade law —
the write wrapped in its own try, the NARROW OSError catch (the disk/
permission class), the failure swallowed SILENTLY (stderr is the teaching
channel — a record-failure warning would pollute it; `return` never `pass`);
the concurrency law — the append composes store_lock's Lock over the home's
parent (the machine-wide flock seam, the inode law inherited); the oracle
law — the intrinsic five ALONE stored (the target's author, the key identity,
the CSRF token never recorded — a record that un-elides is a protocol
violation wearing the protocol's clothes). The reads (the aggregate's
dissolved form): count_by_class + first_repair over the record's lines —
no lock at the reads, the parse defensive (a torn tail line skipped).
The home: REFUSALS_HOME CWD-relative, the env knob PRIORITYTREE_REFUSALS_HOME
read ONCE at import (the key_store school — a moving home mid-process is a
split record).
"""

from __future__ import annotations

import json
import os
from datetime import UTC, datetime
from pathlib import Path
from typing import TYPE_CHECKING, Final, cast

from prioritree.store_lock import Lock

if TYPE_CHECKING:
    from typing import Protocol

    class _Refusal(Protocol):
        """The structural shape the record reads — the three fields, no shared base."""

        expected: str
        found: str
        next_action: str

__all__ = ["REFUSALS_HOME", "count_by_class", "first_repair", "record_refusal"]

# The record home's default (the KEYS_HOME school verbatim, key_store.py:45):
# CWD-relative, per-project state; a named module constant. The env override
# PRIORITYTREE_REFUSALS_HOME the knob from birth (the configurability law),
# read ONCE at import below (the key_store law :43-44 — "read ONCE at boot,
# never per-request"; a moving home mid-process is a split record).
REFUSALS_HOME: Final[Path] = Path(".prioritree/refusals.jsonl")

# The env override's name (the knob read once at import).
_REFUSALS_HOME_ENV: Final[str] = "PRIORITYTREE_REFUSALS_HOME"

# The record's dedicated lock subdirectory (the zero-magic-value law): a path
# no Serialize/CLI/MCP composer can ever pass as a home — the re-entrant
# same-path flock self-deadlock's cure (the lockfile at {parent}/refusals-lock/).
_RECORD_LOCK_DIR: Final[str] = "refusals-lock"


def _resolve_home() -> Path:
    """Resolve the record home ONCE at import: the env override if set, else REFUSALS_HOME.

    Purpose: the knob's ?= form — the env override read ONCE at import into
    the module attribute _resolved_home (the conftest's redirect seam), never
    per-write; the key_store resolve_keys_home school verbatim (an empty or
    absent override falls back to the default — the default is a value, never
    a refusal).
    Refuses when: never.
    Re-run: deterministic given the process environment at import.
    Touches: nothing — a read of the environment mapping.
    Provenance: refusal-record-brief §1 (the home, the env knob); the
    key_store.py:144-161 resolve_keys_home school.
    """
    override = os.environ.get(_REFUSALS_HOME_ENV)
    return Path(override) if override else REFUSALS_HOME


# The resolved home (read once at import — the conftest's redirect seam).
_resolved_home: Path = _resolve_home()


def record_refusal(refusal: _Refusal) -> None:
    """Record the refusal's intrinsic five as one complete JSONL line — the degrade law holding the whole write.

    Purpose: the write at the construction seam — one flat self-describing
    line ({timestamp, class, expected, found, next_action}), sort_keys
    deterministic bytes, one complete line + newline + flush per write (the
    key_store school); the append composes store_lock's Lock over the home's
    parent (the machine-wide flock, the inode law inherited); the timestamp
    the tree's recorded_at idiom (datetime.now(UTC).isoformat(timespec=
    "microseconds")).
    Refuses when: never — the degrade law: the WHOLE write wrapped in one
    try, the NARROW OSError catch (the disk/permission class — a broad
    Exception would hide the module's own bugs), the failure swallowed
    SILENTLY (stderr is the refusal's teaching channel — a record-failure
    warning would pollute it) via `return`, never `pass` — best-effort at
    the refusal path: at a full-disk moment the refusal renders but does
    not record (the residual named honestly at the design synthesis §6).
    Re-run: deterministic in form — the timestamp carries the wall clock
    (each line its own event); the line's bytes deterministic given the
    fields.
    Touches: the record home and its parent's lockfile — the append + the
    flock seam alone; the teaching form NEVER masked (a raising record
    would convert every refusal into a crash — the exact inversion this
    module exists to prevent).
    Provenance: refusal-record-brief §1 (the write, the three laws); the
    design synthesis §6 (the degrade law, the concurrency law, the oracle
    law, the field ruling); store_lock.py (the Lock seam, the inode law).
    """
    try:
        line = json.dumps(
            {
                "timestamp": datetime.now(UTC).isoformat(timespec="microseconds"),
                "class": type(refusal).__name__,
                "expected": refusal.expected,
                "found": refusal.found,
                "next_action": refusal.next_action,
            },
            sort_keys=True,
        ) + "\n"
        with Lock(_resolved_home.parent / _RECORD_LOCK_DIR), _resolved_home.open("a") as handle:
            handle.write(line)
            handle.flush()
    except OSError:
        # The degrade law: swallowed — never raising out of the refusal path,
        # never masking the teaching form (best-effort: at a full-disk moment
        # the refusal renders but does not record).
        return


def _read_lines() -> list[dict[str, object]]:
    """Read the record's complete lines — the defensive parse, a torn tail line skipped.

    Purpose: the reads' shared body — the home read whole when present, each
    complete line parsed; a malformed or trailing partial line SKIPPED, never
    the reader's crash (the append-in-progress window; complete lines stable
    once flushed).
    Refuses when: never — an absent home or empty file yields [] (the reads'
    empty shapes); a torn line is data, never a crash.
    Re-run: deterministic given the record's bytes.
    Touches: nothing — a read of the home when present.
    Provenance: refusal-record-brief §1 (the reads' discipline); the
    key_store load school (the defensive parse).
    """
    try:
        text = _resolved_home.read_text(encoding="utf-8")
    except OSError:
        return []
    lines: list[dict[str, object]] = []
    for raw in text.splitlines():
        try:
            entry: object = json.loads(raw)
        except ValueError:
            continue
        if isinstance(entry, dict):
            lines.append(cast("dict[str, object]", entry))
    return lines


def count_by_class() -> dict[str, int]:
    """Count the record's events by class name — the aggregate's dissolved form (the audit's count over real data).

    Purpose: the class-name → count over the record's complete lines; an
    absent home or empty file yields {} — the read a convenience, never a
    need (the file IS the data; the count over real data, never a faked
    form over an absent record).
    Refuses when: never — the empty shapes are values.
    Re-run: deterministic given the record's bytes.
    Touches: nothing — a read (no lock at the reads: LOCK_EX the writers'
    seam; a locked read would block writers for a convenience).
    Provenance: refusal-record-brief §1 + §4 (the count arc); the design
    synthesis §2 (the aggregate dissolved into the record's reads).
    """
    counts: dict[str, int] = {}
    for entry in _read_lines():
        name = entry.get("class")
        if isinstance(name, str):
            counts[name] = counts.get(name, 0) + 1
    return counts


def first_repair() -> str | None:
    """Return the FIRST recorded line's next_action — the earliest event's own cure; None when empty.

    Purpose: the first-repair pointer over the record's lines — the append
    order chronological, the first line the first event; the pointer the
    first event's next_action, None on the empty record.
    Refuses when: never — the empty shape a value (None).
    Re-run: deterministic given the record's bytes.
    Touches: nothing — a read.
    Provenance: refusal-record-brief §1 + §4 (the pointer arc); the design
    synthesis §2 (the aggregate's pointer riding the record).
    """
    for entry in _read_lines():
        action = entry.get("next_action")
        if isinstance(action, str):
            return action
    return None
