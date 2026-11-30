# Copyright (C) 2026 Mark Losey. All rights reserved.
"""derivation — the composed set's derivation: the spine, the licenses, the draw, the loop.

Purpose: the composed set's derivation (the binary-insertion spine, the license
classes, the verify-sample draw, the contradiction loop — a pure set-keyed
function of (ids, seed, policy, vote_log)); computed per call, never stored —
the derivation IS the record's legibility.
Refuses when: the policy's grammar is wrong (kind exact "binary-insertion-spine",
s >= 1, seed int — the three-part refusal form).
Re-run: pytest tests/test_derivation.py.
Touches: nothing on disk (a pure function).
Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import TYPE_CHECKING, cast

from prioritree.scheduler import schedule_pairs

if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence
    from typing import Literal


@dataclass(frozen=True)
class AskPolicy:
    """AskPolicy — the ask policy as one frozen value (the seventh key's form).

    Purpose: carry the composed set's governing policy — the spine's kind
    (exactly "binary-insertion-spine"), the sample count s (>= 1), the seed,
    and the manifest's payload order (the ask-order prior, never a verdict).
    Refuses when: never at construction — a value type; the grammar policed
    at _refuse_policy, derive's own gate.
    Re-run: idempotent — a frozen, hashable value; equal fields yield equal
    policies.
    Touches: nothing — a pure value.
    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
    """

    kind: str
    s: int
    seed: int
    manifest_order: tuple[str, ...]


@dataclass(frozen=True)
class DerivedSchedule:
    """DerivedSchedule — the composed ask set's one derived whole.

    Purpose: carry the derivation's result — the ask_order (the spine's
    ordered (str, str) pairs), the license_classes map (each pair "counted" |
    "closure-licensed" | "verify-sampled"), the sampled draw, the re_asks
    (the withdrawn cluster re-entering the ask-set), the split_cells (the
    reported splits, never silent) — computed per call, never stored.
    Refuses when: never at construction — a value type; derive owns
    correctness by construction.
    Re-run: idempotent — a frozen value; the same derivation yields equal
    schedules.
    Touches: nothing — a pure value.
    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
    """

    ask_order: tuple[tuple[str, str], ...]
    license_classes: Mapping[tuple[str, str], Literal["counted", "closure-licensed", "verify-sampled"]]
    sampled: frozenset[tuple[str, str]]
    re_asks: tuple[tuple[str, str], ...]
    split_cells: tuple[tuple[str, str], ...]


def derive(
    ids: frozenset[str],
    seed: int,
    policy: AskPolicy,
    vote_log: Sequence[Mapping[str, object]],
) -> DerivedSchedule:
    """Derive the composed ask set — the pure set-keyed whole.

    Purpose: the composed set's whole derivation — the binary-insertion
    spine (the probe's verdict read from the vote_log's weighted form, a
    probe with no verdict the next ask), the license classes, the
    verify-sample draw (the seeded shuffle over the closure-licensed
    skips), the contradiction loop (the poisoned cluster's withdrawal,
    counted pairs never re-asked) — the spine, the licenses, the draw,
    the loop — completed at the later pieces of this authoring.
    Refuses when: the policy's grammar is wrong — _refuse_policy's
    three-part form (kind exact "binary-insertion-spine", s >= 1, seed int).
    Re-run: same (ids, seed, policy, vote_log) → the same DerivedSchedule
    (byte-identical replay; the vote_log set-keyed, its order irrelevant).
    Touches: nothing on disk — a pure function; no store, no time, no
    randomness beyond the seeded permutation.
    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
    """
    _refuse_policy(policy)
    chain: list[str] = []
    ask_order: list[tuple[str, str]] = []
    for item in sorted(ids):
        lo, hi = 0, len(chain)
        while lo < hi:
            mid = (lo + hi) // 2
            probe = (item, chain[mid]) if item < chain[mid] else (chain[mid], item)
            ask_order.append(probe)
            answer = _counted_majority(probe, vote_log)
            # the deterministic tie law: a tie or a new-item win places the new item LEFT of chain[mid]
            if answer is None or answer == ("a" if probe[0] == item else "b"):
                hi = mid
            else:
                lo = mid + 1
        chain.insert(lo, item)
    # the licenses: the settled chain licenses the never-asked pairs — the
    # chain's left-to-right order IS the strength order the spine built, so
    # the item EARLIER (left) beats the later
    asked = set(ask_order)
    license_classes: dict[tuple[str, str], Literal["counted", "closure-licensed", "verify-sampled"]] = {}
    for scheduled in schedule_pairs(ids):
        pair = (scheduled.item_a, scheduled.item_b)
        if pair in asked:
            license_classes[pair] = "counted"
        elif pair[0] in chain and pair[1] in chain:
            license_classes[pair] = "closure-licensed"
    # the s-draw: the closure-licensed pairs id-sorted, the Fisher-Yates
    # permutation driven by random.Random over the signature's own seed
    closure_licensed = sorted(pair for pair, kind in license_classes.items() if kind == "closure-licensed")
    random.Random(seed).shuffle(closure_licensed)
    sampled = frozenset(closure_licensed[: policy.s])
    for pair in sampled:
        license_classes[pair] = "verify-sampled"
    # the contradiction loop: each sampled pair's counted verdict vs its closure
    # license — the UNANIMOUS OPPOSITE withdraws the POISONED CLUSTER (the closure
    # licenses whose chain path crosses the contradicted pair, the affected pairs
    # re-entering the ask-set, their license re-classified "counted"); a SPLIT
    # CELL (the counted verdict a tie) excluded-and-reported, never silent
    re_asks: list[tuple[str, str]] = []
    split_cells: list[tuple[str, str]] = []
    position = {item: slot for slot, item in enumerate(chain)}
    for pair in sorted(sampled):
        verdict = _counted_majority(pair, vote_log)
        if verdict is None:
            carries = any(
                (cast("tuple[str, str]", record["pair"])[0], cast("tuple[str, str]", record["pair"])[1]) == pair
                or (cast("tuple[str, str]", record["pair"])[1], cast("tuple[str, str]", record["pair"])[0]) == pair
                for record in vote_log
            )
            if carries:
                split_cells.append(pair)
            continue
        low, high = sorted((position[pair[0]], position[pair[1]]))
        licensed = "a" if position[pair[0]] == low else "b"
        if verdict == licensed:
            continue
        for skip, skip_license in sorted(license_classes.items()):
            if skip_license != "closure-licensed":
                continue
            skip_low, skip_high = sorted((position[skip[0]], position[skip[1]]))
            if skip_low <= low and skip_high >= high:
                license_classes[skip] = "counted"
                re_asks.append(skip)
    # the cap enforced: counted pairs NEVER re-asked — the counted set and the
    # re-asks disjoint (a violation the derivation's own bug, never a data condition)
    collision = set(re_asks) & asked
    if collision:
        _expected = "the re-asks disjoint from the counted set (counted pairs never re-asked)"
        _found = f"{sorted(collision)} counted yet re-entering the ask-set"
        _next = "the cluster must draw from the closure-licensed skips alone — a derivation bug"
        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
        raise ValueError(_message)
    return DerivedSchedule(
        ask_order=tuple(ask_order),
        license_classes=license_classes,
        sampled=sampled,
        re_asks=tuple(re_asks),
        split_cells=tuple(split_cells),
    )

def _counted_majority(pair: tuple[str, str], vote_log: Sequence[Mapping[str, object]]) -> str | None:
    """Count the pair's weighted majority — the superseded excluded, the citing counted.

    Purpose: read the pair's counted votes from the weighted log — the pair's
    records matched in both orderings (the canonical form; the run already
    scoped by the caller), the exclusion set E = {r.supersedes for r in the
    pair's records if not None} with the cited handles excluded and the
    citing records counted (tally.py:167-185's own walk, a cited form); the
    majority of the counted verdicts mapped positionally — prefer-a the
    pair's first item wins ("a"), prefer-b the second ("b"); a tie among the
    counted verdicts or an empty counted set → None.
    Refuses when: never — a pure reader; the None answer IS the next ask.
    Re-run: deterministic and order-independent over the multiset.
    Touches: nothing — pure over its arguments.
    Provenance: the decision-optimization effort, packet synthesize/pilot-patch, route prioritree-decision-optimization.
    """
    in_pair = [
        record
        for record in vote_log
        if (cast("tuple[str, str]", record["pair"])[0], cast("tuple[str, str]", record["pair"])[1]) == pair
        or (cast("tuple[str, str]", record["pair"])[1], cast("tuple[str, str]", record["pair"])[0]) == pair
    ]
    excluded = {record["supersedes"] for record in in_pair if record["supersedes"] is not None}
    counted = [record for record in in_pair if record["vote_id"] not in excluded]
    prefer_a = sum(1 for record in counted if record["winner"] == "prefer-a")
    prefer_b = sum(1 for record in counted if record["winner"] == "prefer-b")
    if prefer_a > prefer_b:
        return "a"
    if prefer_b > prefer_a:
        return "b"
    return None


def served_subset_declared(schedule: DerivedSchedule, ids: frozenset[str]) -> bool:
    """Check the served ⊆ declared invariant — the pure predicate.

    Purpose: the invariant's check — every served pair sits inside the
    declared universe (the derived closure — spine + samples + re-asks —
    or the legacy full enumeration, schedule_pairs over the ids); pure,
    fired at the tally gate's pre-leg — the walk over the classes lands
    at the later pieces of this authoring.
    Refuses when: never — the check answers a boolean; the refusal belongs
    to the caller (the gate's own act).
    Re-run: pure over (schedule, ids) — the same inputs, the same verdict.
    Touches: nothing on disk — a pure predicate.
    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
    """
    declared = {(scheduled.item_a, scheduled.item_b) for scheduled in schedule_pairs(ids)}
    served = schedule.ask_order + schedule.re_asks
    return all(pair in declared for pair in served)


def _refuse_policy(policy: object) -> None:
    """Refuse a malformed policy — the grammar's three-part refuser.

    Purpose: police the ask-policy grammar at the derivation's gate —
    kind exactly "binary-insertion-spine", s an int >= 1, seed an int; a
    wrong shape refuses ThreePart-shaped (expected / found /
    next-action) — the three checks land at the later pieces of this
    authoring.
    Refuses when: the policy's grammar is wrong — the wrong shape by
    TYPE raises TypeError (not an AskPolicy, s or seed not an int,
    manifest_order not a tuple), the wrong shape by VALUE raises
    ValueError (the kind, s < 1, a duplicate id) — every refusal
    three-part (expected / found / next-action).
    Re-run: pure over the policy argument — the same malformed policy
    refuses identically.
    Touches: nothing on disk — a pure refusal.
    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
    """
    if not isinstance(policy, AskPolicy):
        _expected = "an AskPolicy value"
        _found = type(policy).__name__
        _next = "construct the policy at the register surface"
        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
        raise TypeError(_message)
    if policy.kind != "binary-insertion-spine":
        _expected = "kind exactly 'binary-insertion-spine'"
        _found = f"kind {policy.kind!r}"
        _next = "re-register the run's ask_policy at the spine's kind"
        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
        raise ValueError(_message)
    if type(policy.s) is not int:
        _expected = "s an int"
        _found = f"s {policy.s!r}"
        _next = "re-register the run's ask_policy with the draw count s an int"
        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
        raise TypeError(_message)
    if policy.s < 1:
        _expected = "s an int >= 1"
        _found = f"s {policy.s!r}"
        _next = "re-register the run's ask_policy with the draw count s >= 1"
        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
        raise ValueError(_message)
    if type(policy.seed) is not int:
        _expected = "seed an int"
        _found = f"seed {policy.seed!r}"
        _next = "re-register the run's ask_policy with an integer seed"
        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
        raise TypeError(_message)
    if type(policy.manifest_order) is not tuple:
        _expected = "manifest_order a tuple of ids"
        _found = f"manifest_order {policy.manifest_order!r}"
        _next = "re-register the run's ask_policy at the manifest's payload order"
        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
        raise TypeError(_message)
    if len(policy.manifest_order) != len(set(policy.manifest_order)):
        _expected = "each id once (len and set equal)"
        _found = f"manifest_order {policy.manifest_order!r}"
        _next = "re-register the run's ask_policy at the manifest's payload order, each id once"
        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
        raise ValueError(_message)
