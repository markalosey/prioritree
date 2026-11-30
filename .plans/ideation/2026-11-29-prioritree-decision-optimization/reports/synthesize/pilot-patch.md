<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesize/pilot-patch

**Route:** prioritree-decision-optimization (executing) | **Events:** 34 | **Reports:** 33

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T20:36:21Z |
| 2 | report | togo | 2026-11-29T21:01:21Z |
| 3 | report | togo | 2026-11-29T21:22:08Z |
| 4 | report | togo | 2026-11-29T21:37:38Z |
| 5 | report | togo | 2026-11-29T21:56:22Z |
| 6 | report | togo | 2026-11-29T22:28:38Z |
| 7 | report | togo | 2026-11-29T22:34:46Z |
| 8 | report | togo | 2026-11-29T22:42:00Z |
| 9 | report | togo | 2026-11-29T22:48:24Z |
| 10 | report | togo | 2026-11-29T22:55:54Z |
| 11 | report | togo | 2026-11-29T23:06:45Z |
| 12 | report | togo | 2026-11-29T23:36:47Z |
| 13 | report | togo | 2026-11-29T23:54:17Z |
| 14 | report | togo | 2026-11-29T23:55:04Z |
| 15 | report | togo | 2026-11-30T00:21:19Z |
| 16 | report | togo | 2026-11-30T00:28:56Z |
| 17 | report | togo | 2026-11-30T00:49:57Z |
| 18 | report | togo | 2026-11-30T15:28:00Z |
| 19 | report | togo | 2026-11-30T15:37:05Z |
| 20 | report | togo | 2026-11-30T15:43:19Z |
| 21 | report | togo | 2026-11-30T15:55:57Z |
| 22 | report | togo | 2026-11-30T16:30:39Z |
| 23 | report | togo | 2026-11-30T16:47:33Z |
| 24 | report | togo | 2026-11-30T17:03:49Z |
| 25 | report | togo | 2026-11-30T17:09:09Z |
| 26 | report | togo | 2026-11-30T17:19:40Z |
| 27 | report | togo | 2026-11-30T17:29:25Z |
| 28 | report | togo | 2026-11-30T17:39:30Z |
| 29 | report | togo | 2026-11-30T17:47:01Z |
| 30 | report | togo | 2026-11-30T19:09:26Z |
| 31 | report | togo | 2026-11-30T19:14:21Z |
| 32 | report | togo | 2026-11-30T19:43:48Z |
| 33 | report | togo | 2026-11-30T19:49:40Z |
| 34 | report | togo | 2026-11-30T20:00:09Z |
## Reported by togo — 2026-11-29T21:01:21Z

THE PILOT-LEG-1 PATCH — THE BLOCKED STATE REPORTED HONESTLY (togo; packet synthesize/pilot-patch; route prioritree-decision-optimization; 2026-11-29). THE GOAL'S STATE: NOT LANDED — the patch file .junro/evidence/Q-decision-optimization/pilot-leg1.patch does not exist on disk, and no two line counts are claimed. THE CAUSE, at this seat's own routing: the dispatch's ask names "your patch tool" and the tree's law names "Patch is the one mutation verb", but THIS SEAT'S (togo/統合) callable surface carries NO mutation verb — the routed tools are calculate, friction, glob, grep, junro (packet report), read, test; edit and write are denied by the scaffold and no patch instrument is attached. The gap recorded at the friction ledger (tool-usage, high, immediate-detectability — the handle minted this same session). THE GROUND READ WHOLE, held: the brief (reports/synthesize/pilot.md §1 the derivation module + §5 the first 7 arcs), the design synthesis (decision-design.md §§1-6, 9), the three design legs, and the cited bytes (scheduler.py:75-106 derive_seed's blake2b/8-byte form; tally.py:160-190 the exclusion-set E walk + _count_votes; votes.py:40-60 the record's shape and the class vocabulary; session.py:236-296 the census-aware walk; run_store.py:617-628 the six-key line; policy.py:69-89; the tests' idiom at test_refusal_record.py and test_scheduler.py) — every input the diff needs is in hand; the missing instrument is the WRITE, never the design. THE HONEST FORM: a claim of the two line counts without the file on disk would violate the tree's own law ("No claim without evidence on disk — the report describes, the tree is the truth") — the refusal is the report. THE NEXT-ACTION NAMED: re-dispatch the patch's authoring to a seat carrying the patch/write verb (jikko, the build seat — the brief's own close: "the build jikko's"), with this packet's read-back as the ready input list; the brief at reports/synthesize/pilot.md remains the implementer's whole ground, §1(a)-(e) the algorithm spine whole. THE INVARIANT HELD: silence was not returned; this report is the legitimate completion — "not started" stated at the evidence home's own truth. — togo (統合), the integration seat, read-only by design.
## Reported by togo — 2026-11-29T21:22:08Z

PIECE 1: the derivation module's skeleton — the docstring, imports, types, signatures

```diff
--- /dev/null
+++ b/src/prioritree/derivation.py
@@ -1,0 +1,130 @@
+# Copyright (C) 2026 Mark Losey. All rights reserved.
+"""derivation — the composed set's derivation: the spine, the licenses, the draw, the loop.
+
+Purpose: the composed set's derivation (the binary-insertion spine, the license
+classes, the verify-sample draw, the contradiction loop — a pure set-keyed
+function of (ids, seed, policy, vote_log)); computed per call, never stored —
+the derivation IS the record's legibility.
+Refuses when: the policy's grammar is wrong (kind exact "binary-insertion-spine",
+s >= 1, seed int — the three-part refusal form).
+Re-run: pytest tests/test_derivation.py.
+Touches: nothing on disk (a pure function).
+Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
+"""
+
+from __future__ import annotations
+
+from dataclasses import dataclass
+from typing import TYPE_CHECKING
+
+from prioritree.scheduler import schedule_pairs
+
+if TYPE_CHECKING:
+    from collections.abc import Mapping, Sequence
+    from typing import Literal
+
+
+@dataclass(frozen=True)
+class AskPolicy:
+    """AskPolicy — the ask policy as one frozen value (the seventh key's form).
+
+    Purpose: carry the composed set's governing policy — the spine's kind
+    (exactly "binary-insertion-spine"), the sample count s (>= 1), the seed,
+    and the manifest's payload order (the ask-order prior, never a verdict).
+    Refuses when: never at construction — a value type; the grammar policed
+    at _refuse_policy, derive's own gate.
+    Re-run: idempotent — a frozen, hashable value; equal fields yield equal
+    policies.
+    Touches: nothing — a pure value.
+    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
+    """
+
+    kind: str
+    s: int
+    seed: int
+    manifest_order: tuple[str, ...]
+
+
+@dataclass(frozen=True)
+class DerivedSchedule:
+    """DerivedSchedule — the composed ask set's one derived whole.
+
+    Purpose: carry the derivation's result — the ask_order (the spine's
+    ordered (str, str) pairs), the license_classes map (each pair "counted" |
+    "closure-licensed" | "verify-sampled"), the sampled draw, the re_asks
+    (the withdrawn cluster re-entering the ask-set), the split_cells (the
+    reported splits, never silent) — computed per call, never stored.
+    Refuses when: never at construction — a value type; derive owns
+    correctness by construction.
+    Re-run: idempotent — a frozen value; the same derivation yields equal
+    schedules.
+    Touches: nothing — a pure value.
+    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
+    """
+
+    ask_order: tuple[tuple[str, str], ...]
+    license_classes: Mapping[tuple[str, str], Literal["counted", "closure-licensed", "verify-sampled"]]
+    sampled: frozenset[tuple[str, str]]
+    re_asks: tuple[tuple[str, str], ...]
+    split_cells: tuple[tuple[str, str], ...]
+
+
+def derive(
+    ids: frozenset[str],
+    seed: int,
+    policy: AskPolicy,
+    vote_log: Sequence[Mapping[str, object]],
+) -> DerivedSchedule:
+    """Derive the composed ask set — the pure set-keyed whole.
+
+    Purpose: the composed set's whole derivation — the binary-insertion
+    spine (the probe's verdict read from the vote_log's weighted form, a
+    probe with no verdict the next ask), the license classes, the
+    verify-sample draw (the seeded shuffle over the closure-licensed
+    skips), the contradiction loop (the poisoned cluster's withdrawal,
+    counted pairs never re-asked) — the spine, the licenses, the draw,
+    the loop — completed at the later pieces of this authoring.
+    Refuses when: the policy's grammar is wrong — _refuse_policy's
+    three-part form (kind exact "binary-insertion-spine", s >= 1, seed int).
+    Re-run: same (ids, seed, policy, vote_log) → the same DerivedSchedule
+    (byte-identical replay; the vote_log set-keyed, its order irrelevant).
+    Touches: nothing on disk — a pure function; no store, no time, no
+    randomness beyond the seeded permutation.
+    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
+    """
+    raise NotImplementedError
+
+
+def served_subset_declared(schedule: DerivedSchedule, ids: frozenset[str]) -> bool:
+    """Check the served ⊆ declared invariant — the pure predicate.
+
+    Purpose: the invariant's check — every served pair sits inside the
+    declared universe (the derived closure — spine + samples + re-asks —
+    or the legacy full enumeration, schedule_pairs over the ids); pure,
+    fired at the tally gate's pre-leg — the walk over the classes lands
+    at the later pieces of this authoring.
+    Refuses when: never — the check answers a boolean; the refusal belongs
+    to the caller (the gate's own act).
+    Re-run: pure over (schedule, ids) — the same inputs, the same verdict.
+    Touches: nothing on disk — a pure predicate.
+    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
+    """
+    raise NotImplementedError
+
+
+def _refuse_policy(policy: object) -> None:
+    """Refuse a malformed policy — the grammar's three-part refuser.
+
+    Purpose: police the ask-policy grammar at the derivation's gate —
+    kind exactly "binary-insertion-spine", s an int >= 1, seed an int; a
+    wrong shape refuses ThreePart-shaped (expected / found /
+    next-action) — the three checks land at the later pieces of this
+    authoring.
+    Refuses when: the policy's grammar is wrong — the wrong kind, s not
+    an int >= 1, seed not an int (the three-part refusal form).
+    Re-run: pure over the policy argument — the same malformed policy
+    refuses identically.
+    Touches: nothing on disk — a pure refusal.
+    Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
+    """
+    raise NotImplementedError
```
## Reported by togo — 2026-11-29T21:37:38Z

PIECE 2: the spine — the weighted-log reader + the binary-insertion body

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -117,4 +117,58 @@
     """
-    raise NotImplementedError
+    _refuse_policy(policy)
+    chain: list[str] = []
+    ask_order: list[tuple[str, str]] = []
+    for item in sorted(ids):
+        lo, hi = 0, len(chain)
+        while lo < hi:
+            mid = (lo + hi) // 2
+            probe = (item, chain[mid]) if item < chain[mid] else (chain[mid], item)
+            ask_order.append(probe)
+            answer = _counted_majority(probe, vote_log)
+            # the deterministic tie law: a tie or a new-item win places the new item LEFT of chain[mid]
+            if answer is None or answer == ("a" if probe[0] == item else "b"):
+                hi = mid
+            else:
+                lo = mid + 1
+        chain.insert(lo, item)
+    # the license classes, the s-draw, the contradiction loop — the later pieces of this authoring
+    return DerivedSchedule(
+        ask_order=tuple(ask_order),
+        license_classes={},
+        sampled=frozenset(),
+        re_asks=(),
+        split_cells=(),
+    )
+
+def _counted_majority(pair: tuple[str, str], vote_log: Sequence[Mapping[str, object]]) -> str | None:
+    """Counted majority — the pair's weighted verdict, the superseded excluded.
+
+    Purpose: read the pair's counted votes from the weighted log — the pair's
+    records matched in both orderings (the canonical form; the run already
+    scoped by the caller), the exclusion set E = {r.supersedes for r in the
+    pair's records if not None} with the cited handles excluded and the
+    citing records counted (tally.py:167-185's own walk, a cited form); the
+    majority of the counted verdicts mapped positionally — prefer-a the
+    pair's first item wins ("a"), prefer-b the second ("b"); a tie among the
+    counted verdicts or an empty counted set → None.
+    Refuses when: never — a pure reader; the None answer IS the next ask.
+    Re-run: deterministic and order-independent over the multiset.
+    Touches: nothing — pure over its arguments.
+    Provenance: the decision-optimization effort, packet synthesize/pilot-patch, route prioritree-decision-optimization.
+    """
+    in_pair = [
+        record
+        for record in vote_log
+        if (record["pair"][0], record["pair"][1]) == pair
+        or (record["pair"][1], record["pair"][0]) == pair
+    ]
+    excluded = {record["supersedes"] for record in in_pair if record["supersedes"] is not None}
+    counted = [record for record in in_pair if record["vote_id"] not in excluded]
+    prefer_a = sum(1 for record in counted if record["winner"] == "prefer-a")
+    prefer_b = sum(1 for record in counted if record["winner"] == "prefer-b")
+    if prefer_a > prefer_b:
+        return "a"
+    if prefer_b > prefer_a:
+        return "b"
+    return None
 
 

## Reported by togo — 2026-11-29T21:56:22Z

PIECE 3: the license classes + the s-draw — the closure licensing, the classification map, the seeded Fisher-Yates draw

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -14,6 +14,7 @@
 
 from __future__ import annotations
 
+import random
 from dataclasses import dataclass
 from typing import TYPE_CHECKING
 
@@ -108,14 +109,36 @@
             else:
                 lo = mid + 1
         chain.insert(lo, item)
-    # the license classes, the s-draw, the contradiction loop — the later pieces of this authoring
-    return DerivedSchedule(
-        ask_order=tuple(ask_order),
-        license_classes={},
-        sampled=frozenset(),
-        re_asks=(),
-        split_cells=(),
-    )
+    # the closure licensing: the settled chain licenses the never-asked pairs —
+    # the chain's left-to-right order IS the strength order (the spine built it so):
+    # the item EARLIER in the chain (left = stronger) beats the later
+    asked = set(ask_order)
+    license_classes: dict[tuple[str, str], Literal["counted", "closure-licensed", "verify-sampled"]] = {}
+    for scheduled in schedule_pairs(ids):
+        pair = (scheduled.item_a, scheduled.item_b)
+        if pair in asked:
+            license_classes[pair] = "counted"
+        elif pair[0] in chain and pair[1] in chain:
+            license_classes[pair] = "closure-licensed"
+    # the s-draw: the closure-licensed pairs as an id-sorted list (each pair
+    # internally id-sorted, the list sorted lexicographically), the Fisher-Yates
+    # permutation driven by random.Random(policy.seed), the first policy.s pairs
+    # of the permuted list the sampled frozenset — re-classified "verify-sampled"
+    closure_licensed = sorted(
+        pair for pair, license in license_classes.items() if license == "closure-licensed"
+    )
+    random.Random(policy.seed).shuffle(closure_licensed)
+    sampled = frozenset(closure_licensed[: policy.s])
+    for pair in sampled:
+        license_classes[pair] = "verify-sampled"
+    # the contradiction loop + the invariant — the later pieces of this authoring
+    return DerivedSchedule(
+        ask_order=tuple(ask_order),
+        license_classes=license_classes,
+        sampled=sampled,
+        re_asks=(),
+        split_cells=(),
+    )
 
 def _counted_majority(pair: tuple[str, str], vote_log: Sequence[Mapping[str, object]]) -> str | None:
     """Counted majority — the pair's weighted verdict, the superseded excluded.
```
## Reported by togo — 2026-11-29T22:28:38Z

PIECE 4: the contradiction loop + the invariant + the refuser — the module's final section

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -131,14 +131,74 @@
     sampled = frozenset(closure_licensed[: policy.s])
     for pair in sampled:
         license_classes[pair] = "verify-sampled"
-    # the contradiction loop + the invariant — the later pieces of this authoring
-    return DerivedSchedule(
-        ask_order=tuple(ask_order),
-        license_classes=license_classes,
-        sampled=sampled,
-        re_asks=(),
-        split_cells=(),
-    )
+    # the contradiction loop: each sampled pair's counted verdict vs its closure
+    # license — the UNANIMOUS OPPOSITE (the majority contradicting the license)
+    # withdraws the POISONED CLUSTER (every closure license whose chain path
+    # crosses the contradicted pair — the license rests on that path, the
+    # design's §3 form), the affected pairs re-entering the ask-set with their
+    # license re-classified "counted" (they will be asked); a SPLIT CELL (the
+    # counted verdict a tie, or class-split evidence in the vote log)
+    # excluded-and-reported in split_cells, never silent (keisan §3f's cell
+    # rule); counted pairs NEVER re-asked — the cap enforced below
+    re_asks: list[tuple[str, str]] = []
+    split_cells: list[tuple[str, str]] = []
+    position = {item: slot for slot, item in enumerate(chain)}
+    for pair in sorted(sampled):
+        verdict = _counted_majority(pair, vote_log)
+        # the pair's counted records — the same canonical matching + exclusion
+        # the verdict rides (tally.py:167-185's walk), read here for the split
+        # evidence a bare verdict cannot carry
+        in_pair = [
+            record
+            for record in vote_log
+            if (record["pair"][0], record["pair"][1]) == pair
+            or (record["pair"][1], record["pair"][0]) == pair
+        ]
+        excluded = {record["supersedes"] for record in in_pair if record["supersedes"] is not None}
+        counted = [record for record in in_pair if record["vote_id"] not in excluded]
+        if not counted:
+            continue  # a pending sample — the next ask, never a split
+        classes = {record["comparator_class"] for record in counted}
+        class_split = any(
+            left["winner"] != right["winner"]
+            for left in counted
+            for right in counted
+            if left["comparator_class"] != right["comparator_class"]
+        )
+        if verdict is None or class_split:
+            split_cells.append(pair)  # excluded-and-reported, never silent
+            continue
+        if len(classes) < 2:
+            continue  # one class only — the verdict not yet both-classes unanimous
+        low, high = sorted((position[pair[0]], position[pair[1]]))
+        licensed = "a" if position[pair[0]] == low else "b"
+        if verdict == licensed:
+            continue  # the license verified — the audit's clean cell
+        # the poisoned cluster: the closure licenses whose chain path crosses
+        # the contradicted pair — withdrawn, the pairs re-entering the ask-set
+        for skip, skip_license in sorted(license_classes.items()):
+            if skip_license != "closure-licensed":
+                continue
+            skip_low, skip_high = sorted((position[skip[0]], position[skip[1]]))
+            if skip_low <= low and skip_high >= high:
+                license_classes[skip] = "counted"
+                re_asks.append(skip)
+    # the cap enforced: counted pairs never re-asked — the re-asks disjoint from
+    # the spine's asked pairs and the samples (a violation the derivation's own
+    # bug, never a data condition — the guard the catch instrument)
+    collision = set(re_asks) & (set(ask_order) | set(sampled))
+    if collision:
+        _expected = "the re-asks disjoint from the counted set (counted pairs never re-asked)"
+        _found = f"{sorted(collision)} counted yet re-entering the ask-set"
+        _next = "the cluster must draw from the closure-licensed skips alone — a derivation bug"
+        raise ValueError(f"refused — expected: {_expected} | found: {_found} | next: {_next}")
+    return DerivedSchedule(
+        ask_order=tuple(ask_order),
+        license_classes=license_classes,
+        sampled=sampled,
+        re_asks=tuple(re_asks),
+        split_cells=tuple(split_cells),
+    )
 
 def _counted_majority(pair: tuple[str, str], vote_log: Sequence[Mapping[str, object]]) -> str | None:
     """Counted majority — the pair's weighted verdict, the superseded excluded.
@@ -187,7 +247,9 @@
     Touches: nothing on disk — a pure predicate.
     Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
     """
-    raise NotImplementedError
+    declared = {(scheduled.item_a, scheduled.item_b) for scheduled in schedule_pairs(ids)}
+    served = schedule.ask_order + schedule.re_asks
+    return all(pair in declared for pair in served)
 
 
 def _refuse_policy(policy: object) -> None:
@@ -205,4 +267,28 @@
     Touches: nothing on disk — a pure refusal.
     Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
     """
-    raise NotImplementedError
+    if not isinstance(policy, AskPolicy):
+        _expected = "an AskPolicy value"
+        _found = type(policy).__name__
+        _next = "construct the policy at the register surface"
+        raise ValueError(f"refused — expected: {_expected} | found: {_found} | next: {_next}")
+    if policy.kind != "binary-insertion-spine":
+        _expected = "kind exactly 'binary-insertion-spine'"
+        _found = f"kind {policy.kind!r}"
+        _next = "re-register the run's ask_policy at the spine's kind"
+        raise ValueError(f"refused — expected: {_expected} | found: {_found} | next: {_next}")
+    if isinstance(policy.s, bool) or not isinstance(policy.s, int) or policy.s < 1:
+        _expected = "s an int >= 1"
+        _found = f"s {policy.s!r}"
+        _next = "re-register the run's ask_policy with the draw count s >= 1"
+        raise ValueError(f"refused — expected: {_expected} | found: {_found} | next: {_next}")
+    if isinstance(policy.seed, bool) or not isinstance(policy.seed, int):
+        _expected = "seed an int"
+        _found = f"seed {policy.seed!r}"
+        _next = "re-register the run's ask_policy with an integer seed"
+        raise ValueError(f"refused — expected: {_expected} | found: {_found} | next: {_next}")
+    if not isinstance(policy.manifest_order, tuple) or len(policy.manifest_order) != len(set(policy.manifest_order)):
+        _expected = "manifest_order a tuple matching the ids (len equal, set equal)"
+        _found = f"manifest_order {policy.manifest_order!r}"
+        _next = "re-register the run's ask_policy at the manifest's payload order, each id once"
+        raise ValueError(f"refused — expected: {_expected} | found: {_found} | next: {_next}")
```
## Reported by togo — 2026-11-29T22:34:46Z

PIECE 5: the test file's skeleton + arcs 1-4

```diff
--- /dev/null
+++ b/tests/test_derivation.py
@@ -1,0 +1,138 @@
+# Copyright (C) 2026 Mark Losey. All rights reserved.
+"""The derivation unit's tests — the pure function's arcs (pilot.md §5).
+
+Purpose: the derivation module's arcs — the pure function's laws: the
+deterministic replay (the same inputs twice, the equal schedule), the
+set-keyed law (the manifest order never a verdict), the spine's ask
+counts (n=4 exactly 5, n=13 exactly 37 — the binary-insertion worst
+case at the crafted consistent verdict streams).
+Refuses when: N/A — a test module.
+Re-run: pytest tests/test_derivation.py.
+Touches: nothing — the synthetic logs inline.
+Provenance: the decision-optimization effort, packet build/pilot.
+"""
+
+from collections.abc import Sequence
+from itertools import combinations
+
+from prioritree.derivation import AskPolicy, DerivedSchedule, derive, served_subset_declared
+
+
+def _log(pairs_and_verdicts: Sequence[tuple[tuple[str, str], str]]) -> list[dict[str, object]]:
+    """log the synthetic vote-log records — the votes.py-shaped dicts the arcs share.
+
+    Purpose: build the synthetic vote records inline — one record per
+    (pair, verdict) carry, the votes.py field shape (vote_id, run_id,
+    pair, winner, comparator_id, comparator_class, notes, supersedes)
+    exactly as derivation's _counted_majority reads them: the pair
+    canonical, the winner the positional verdict, the supersedes None,
+    the vote_id mint-order unique per record.
+    Refuses when: never — a test builder; the arcs assert, never gate.
+    Re-run: deterministic — the mint order the input's own order.
+    Touches: nothing — the records live in memory alone.
+    Provenance: the decision-optimization effort, packet build/pilot.
+    """
+    return [
+        {
+            "vote_id": f"VOTE-{position:04d}",
+            "run_id": "synthetic",
+            "pair": pair,
+            "winner": verdict,
+            "comparator_id": f"comparator-{position:04d}",
+            "comparator_class": "human",
+            "notes": None,
+            "supersedes": None,
+        }
+        for position, (pair, verdict) in enumerate(pairs_and_verdicts, start=1)
+    ]
+
+
+def test_derive_is_deterministic() -> None:
+    """The same (ids, seed, policy, vote_log) twice — the equal DerivedSchedule."""
+    ids = frozenset({"a", "b", "c", "d"})
+    policy = AskPolicy(
+        kind="binary-insertion-spine",
+        s=1,
+        seed=7,
+        manifest_order=("a", "b", "c", "d"),
+    )
+    vote_log = _log([
+        (("a", "b"), "prefer-b"),
+        (("a", "c"), "prefer-b"),
+        (("b", "c"), "prefer-b"),
+        (("b", "d"), "prefer-b"),
+        (("c", "d"), "prefer-b"),
+    ])
+    first: DerivedSchedule = derive(ids, 7, policy, vote_log)
+    second: DerivedSchedule = derive(ids, 7, policy, vote_log)
+    assert first == second
+
+
+def test_derive_is_set_keyed() -> None:
+    """The same id SET at two manifest orders — the same class and sample SETS."""
+    ids = frozenset({"a", "b", "c", "d"})
+    forward = AskPolicy(
+        kind="binary-insertion-spine",
+        s=1,
+        seed=7,
+        manifest_order=("a", "b", "c", "d"),
+    )
+    reverse = AskPolicy(
+        kind="binary-insertion-spine",
+        s=1,
+        seed=7,
+        manifest_order=("d", "c", "b", "a"),
+    )
+    vote_log = _log([
+        (("a", "b"), "prefer-b"),
+        (("a", "c"), "prefer-b"),
+        (("b", "c"), "prefer-b"),
+        (("b", "d"), "prefer-b"),
+        (("c", "d"), "prefer-b"),
+    ])
+    first = derive(ids, 7, forward, vote_log)
+    second = derive(ids, 7, reverse, vote_log)
+    # the ask_order may differ — the SETS never
+    assert set(first.ask_order) == set(second.ask_order)
+    assert first.license_classes == second.license_classes
+    assert first.sampled == second.sampled
+
+
+def test_spine_ask_count_n4() -> None:
+    """n=4 at the consistent log — exactly 5 spine asks (1 + 2 + 2)."""
+    ids = frozenset({"a", "b", "c", "d"})
+    policy = AskPolicy(
+        kind="binary-insertion-spine",
+        s=1,
+        seed=7,
+        manifest_order=("a", "b", "c", "d"),
+    )
+    # the known chain d > c > b > a (every probe's new item the winner,
+    # every binary search its full depth): 0 + 1 + 2 + 2 = 5 asks exactly
+    vote_log = _log([
+        (("a", "b"), "prefer-b"),
+        (("a", "c"), "prefer-b"),
+        (("b", "c"), "prefer-b"),
+        (("b", "d"), "prefer-b"),
+        (("c", "d"), "prefer-b"),
+    ])
+    schedule = derive(ids, 7, policy, vote_log)
+    assert len(schedule.ask_order) == 5
+
+
+def test_spine_ask_count_n13() -> None:
+    """n=13 at the consistent log — exactly 37 spine asks (the worst case)."""
+    ids = frozenset(f"i{number:02d}" for number in range(1, 14))
+    policy = AskPolicy(
+        kind="binary-insertion-spine",
+        s=10,
+        seed=11,
+        manifest_order=tuple(sorted(ids)),
+    )
+    # the same adversarial truth at the lived n: every canonical pair's
+    # lex-later item the stronger (prefer-b) — the chain settles to the
+    # reverse-sorted order, every insertion its full depth, the sum
+    # ceil(log2(k)) over k = 2..13 exactly 37
+    vote_log = _log([(pair, "prefer-b") for pair in combinations(sorted(ids), 2)])
+    schedule = derive(ids, 11, policy, vote_log)
+    assert len(schedule.ask_order) == 37
```
## Reported by togo — 2026-11-29T22:42:00Z

PIECE 6: the test file's arcs 5-7 — the draw, the withdrawal, the cap — the authoring whole

```diff
--- a/tests/test_derivation.py
+++ b/tests/test_derivation.py
@@ -136,3 +136,124 @@
     vote_log = _log([(pair, "prefer-b") for pair in combinations(sorted(ids), 2)])
     schedule = derive(ids, 11, policy, vote_log)
     assert len(schedule.ask_order) == 37
+
+
+def test_sample_draw_seed_reproducible() -> None:
+    """The same seed the same sampled set; a different seed a different draw over the same licensed set."""
+    ids = frozenset({"a", "b", "c", "d"})
+    # the shallow chain a > b > c > d (every probe the settled item's win): 4 spine
+    # asks, the licensed skips exactly {("a", "c"), ("a", "d")} — the licensed set
+    # the seed never touches, stable at both seeds
+    vote_log = _log([
+        (("a", "b"), "prefer-a"),
+        (("b", "c"), "prefer-a"),
+        (("b", "d"), "prefer-a"),
+        (("c", "d"), "prefer-a"),
+    ])
+    licensed = {("a", "c"), ("a", "d")}
+    seed_seven = AskPolicy(
+        kind="binary-insertion-spine",
+        s=1,
+        seed=7,
+        manifest_order=("a", "b", "c", "d"),
+    )
+    seed_eight = AskPolicy(
+        kind="binary-insertion-spine",
+        s=1,
+        seed=8,
+        manifest_order=("a", "b", "c", "d"),
+    )
+    first = derive(ids, 7, seed_seven, vote_log)
+    second = derive(ids, 7, seed_seven, vote_log)
+    third = derive(ids, 8, seed_eight, vote_log)
+    # the same seed — the same sampled set (the draw's replay law)
+    assert first.sampled == second.sampled
+    # a different seed — a different draw over the same licensed set
+    assert first.sampled != third.sampled
+    assert first.sampled <= licensed
+    assert third.sampled <= licensed
+
+
+def test_contradiction_withdraws_cluster() -> None:
+    """A sampled pair's unanimous opposite verdict — the poisoned cluster withdrawn, never silent."""
+    ids = frozenset({"a", "b", "c", "d"})
+    # the spine's truth a > b > c > d (4 asks) puts item-a ("a") above
+    # item-b ("c") at the licensed skip ("a", "c"); the sampled pair's counted
+    # votes say the opposite UNANIMOUSLY — both classes, one winner ("c")
+    vote_log = _log([
+        (("a", "b"), "prefer-a"),
+        (("b", "c"), "prefer-a"),
+        (("b", "d"), "prefer-a"),
+        (("c", "d"), "prefer-a"),
+        (("a", "c"), "prefer-b"),
+    ])
+    vote_log.append(
+        {
+            "vote_id": "VOTE-9001",
+            "run_id": "synthetic",
+            "pair": ("a", "c"),
+            "winner": "prefer-b",
+            "comparator_id": "llm-judge",
+            "comparator_class": "llm",
+            "notes": None,
+            "supersedes": None,
+        }
+    )
+    policy = AskPolicy(
+        kind="binary-insertion-spine",
+        s=1,
+        seed=7,
+        manifest_order=("a", "b", "c", "d"),
+    )
+    schedule = derive(ids, 7, policy, vote_log)
+    # seed 7 draws ("a", "c") — the verify-sample carrying the contradiction
+    assert schedule.license_classes[("a", "c")] == "verify-sampled"
+    # the poisoned cluster: ("a", "d")'s closure path crosses the contradicted
+    # pair — withdrawn, the affected pair in re_asks, its license re-classified
+    assert schedule.re_asks == (("a", "d"),)
+    assert schedule.license_classes[("a", "d")] == "counted"
+    # the contradiction reported honestly: a withdrawal, never a split — the
+    # verdict unanimous, the sampled pair itself never re-entered
+    assert schedule.split_cells == ()
+    assert ("a", "c") not in schedule.re_asks
+
+
+def test_counted_never_reasked() -> None:
+    """The counted pairs never re-asked — asks + re-asks cap at the C(n, 2) floor-min."""
+    ids = frozenset({"a", "b", "c", "d"})
+    # the withdrawing fixture (the cluster's one pair re-entering the ask-set):
+    # the counted set and the re_asks list carry the cap's every side at n=4
+    vote_log = _log([
+        (("a", "b"), "prefer-a"),
+        (("b", "c"), "prefer-a"),
+        (("b", "d"), "prefer-a"),
+        (("c", "d"), "prefer-a"),
+        (("a", "c"), "prefer-b"),
+    ])
+    vote_log.append(
+        {
+            "vote_id": "VOTE-9001",
+            "run_id": "synthetic",
+            "pair": ("a", "c"),
+            "winner": "prefer-b",
+            "comparator_id": "llm-judge",
+            "comparator_class": "llm",
+            "notes": None,
+            "supersedes": None,
+        }
+    )
+    policy = AskPolicy(
+        kind="binary-insertion-spine",
+        s=1,
+        seed=7,
+        manifest_order=("a", "b", "c", "d"),
+    )
+    schedule = derive(ids, 7, policy, vote_log)
+    # the counted set (the spine's asked pairs) and the re_asks list disjoint
+    assert set(schedule.ask_order).isdisjoint(schedule.re_asks)
+    # the sampled contradicting pair itself never re-entered
+    assert schedule.sampled.isdisjoint(schedule.re_asks)
+    # the re-entering pairs sit inside the declared universe — the cap's floor
+    assert served_subset_declared(schedule, ids)
+    # the floor-min form: asks + re-asks never exceed the full pair universe
+    assert len(schedule.ask_order) + len(schedule.re_asks) <= 4 * 3 // 2
```

## Reported by togo — 2026-11-29T22:48:24Z

PIECE 2 rev 2: the hunk header's counts corrected — @@ -117,4 +117,58 @@ → @@ -117,4 +117,59 @@

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -117,4 +117,59 @@
     """
-    raise NotImplementedError
+    _refuse_policy(policy)
+    chain: list[str] = []
+    ask_order: list[tuple[str, str]] = []
+    for item in sorted(ids):
+        lo, hi = 0, len(chain)
+        while lo < hi:
+            mid = (lo + hi) // 2
+            probe = (item, chain[mid]) if item < chain[mid] else (chain[mid], item)
+            ask_order.append(probe)
+            answer = _counted_majority(probe, vote_log)
+            # the deterministic tie law: a tie or a new-item win places the new item LEFT of chain[mid]
+            if answer is None or answer == ("a" if probe[0] == item else "b"):
+                hi = mid
+            else:
+                lo = mid + 1
+        chain.insert(lo, item)
+    # the license classes, the s-draw, the contradiction loop — the later pieces of this authoring
+    return DerivedSchedule(
+        ask_order=tuple(ask_order),
+        license_classes={},
+        sampled=frozenset(),
+        re_asks=(),
+        split_cells=(),
+    )
+
+def _counted_majority(pair: tuple[str, str], vote_log: Sequence[Mapping[str, object]]) -> str | None:
+    """Counted majority — the pair's weighted verdict, the superseded excluded.
+
+    Purpose: read the pair's counted votes from the weighted log — the pair's
+    records matched in both orderings (the canonical form; the run already
+    scoped by the caller), the exclusion set E = {r.supersedes for r in the
+    pair's records if not None} with the cited handles excluded and the
+    citing records counted (tally.py:167-185's own walk, a cited form); the
+    majority of the counted verdicts mapped positionally — prefer-a the
+    pair's first item wins ("a"), prefer-b the second ("b"); a tie among the
+    counted verdicts or an empty counted set → None.
+    Refuses when: never — a pure reader; the None answer IS the next ask.
+    Re-run: deterministic and order-independent over the multiset.
+    Touches: nothing — pure over its arguments.
+    Provenance: the decision-optimization effort, packet synthesize/pilot-patch, route prioritree-decision-optimization.
+    """
+    in_pair = [
+        record
+        for record in vote_log
+        if (record["pair"][0], record["pair"][1]) == pair
+        or (record["pair"][1], record["pair"][0]) == pair
+    ]
+    excluded = {record["supersedes"] for record in in_pair if record["supersedes"] is not None}
+    counted = [record for record in in_pair if record["vote_id"] not in excluded]
+    prefer_a = sum(1 for record in counted if record["winner"] == "prefer-a")
+    prefer_b = sum(1 for record in counted if record["winner"] == "prefer-b")
+    if prefer_a > prefer_b:
+        return "a"
+    if prefer_b > prefer_a:
+        return "b"
+    return None
 
 
```
## Reported by togo — 2026-11-29T22:55:54Z

PIECE 2 rev 3: regenerated at the file's true bytes — the spine's section

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -94,4 +94,59 @@
     """
-    raise NotImplementedError
+    _refuse_policy(policy)
+    chain: list[str] = []
+    ask_order: list[tuple[str, str]] = []
+    for item in sorted(ids):
+        lo, hi = 0, len(chain)
+        while lo < hi:
+            mid = (lo + hi) // 2
+            probe = (item, chain[mid]) if item < chain[mid] else (chain[mid], item)
+            ask_order.append(probe)
+            answer = _counted_majority(probe, vote_log)
+            # the deterministic tie law: a tie or a new-item win places the new item LEFT of chain[mid]
+            if answer is None or answer == ("a" if probe[0] == item else "b"):
+                hi = mid
+            else:
+                lo = mid + 1
+        chain.insert(lo, item)
+    # the license classes, the s-draw, the contradiction loop — the later pieces of this authoring
+    return DerivedSchedule(
+        ask_order=tuple(ask_order),
+        license_classes={},
+        sampled=frozenset(),
+        re_asks=(),
+        split_cells=(),
+    )
+
+def _counted_majority(pair: tuple[str, str], vote_log: Sequence[Mapping[str, object]]) -> str | None:
+    """Counted majority — the pair's weighted verdict, the superseded excluded.
+
+    Purpose: read the pair's counted votes from the weighted log — the pair's
+    records matched in both orderings (the canonical form; the run already
+    scoped by the caller), the exclusion set E = {r.supersedes for r in the
+    pair's records if not None} with the cited handles excluded and the
+    citing records counted (tally.py:167-185's own walk, a cited form); the
+    majority of the counted verdicts mapped positionally — prefer-a the
+    pair's first item wins ("a"), prefer-b the second ("b"); a tie among the
+    counted verdicts or an empty counted set → None.
+    Refuses when: never — a pure reader; the None answer IS the next ask.
+    Re-run: deterministic and order-independent over the multiset.
+    Touches: nothing — pure over its arguments.
+    Provenance: the decision-optimization effort, packet synthesize/pilot-patch, route prioritree-decision-optimization.
+    """
+    in_pair = [
+        record
+        for record in vote_log
+        if (record["pair"][0], record["pair"][1]) == pair
+        or (record["pair"][1], record["pair"][0]) == pair
+    ]
+    excluded = {record["supersedes"] for record in in_pair if record["supersedes"] is not None}
+    counted = [record for record in in_pair if record["vote_id"] not in excluded]
+    prefer_a = sum(1 for record in counted if record["winner"] == "prefer-a")
+    prefer_b = sum(1 for record in counted if record["winner"] == "prefer-b")
+    if prefer_a > prefer_b:
+        return "a"
+    if prefer_b > prefer_a:
+        return "b"
+    return None
 
 
```
## Reported by togo — 2026-11-29T23:06:45Z

PIECE 2 rev 4: the findings' fixes — the docstring's mood, the import's removal, the typed record

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -15,129 +15,127 @@
 from __future__ import annotations
 
 from dataclasses import dataclass
-from typing import TYPE_CHECKING
+from typing import TYPE_CHECKING, cast
 
-from prioritree.scheduler import schedule_pairs
-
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
     # the license classes, the s-draw, the contradiction loop — the later pieces of this authoring
     return DerivedSchedule(
         ask_order=tuple(ask_order),
         license_classes={},
         sampled=frozenset(),
         re_asks=(),
         split_cells=(),
     )
 
 def _counted_majority(pair: tuple[str, str], vote_log: Sequence[Mapping[str, object]]) -> str | None:
-    """Counted majority — the pair's weighted verdict, the superseded excluded.
+    """Count the pair's weighted majority — the superseded excluded, the citing counted.
 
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
-        if (record["pair"][0], record["pair"][1]) == pair
-        or (record["pair"][1], record["pair"][0]) == pair
+        if (cast("tuple[str, str]", record["pair"])[0], cast("tuple[str, str]", record["pair"])[1]) == pair
+        or (cast("tuple[str, str]", record["pair"])[1], cast("tuple[str, str]", record["pair"])[0]) == pair
     ]
     excluded = {record["supersedes"] for record in in_pair if record["supersedes"] is not None}
     counted = [record for record in in_pair if record["vote_id"] not in excluded]
```
## Reported by togo — 2026-11-29T23:36:47Z

PIECE 7: the licenses + the draw + the loop + the two bodies — the module complete, regenerated at the file.

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -15,6 +15,9 @@
 from __future__ import annotations
 
+import random
 from dataclasses import dataclass
 from typing import TYPE_CHECKING, cast
 
+from prioritree.scheduler import schedule_pairs
+
 if TYPE_CHECKING:
@@ -108,11 +111,67 @@
         chain.insert(lo, item)
-    # the license classes, the s-draw, the contradiction loop — the later pieces of this authoring
-    return DerivedSchedule(
-        ask_order=tuple(ask_order),
-        license_classes={},
-        sampled=frozenset(),
-        re_asks=(),
-        split_cells=(),
-    )
+    # the licenses: the settled chain licenses the never-asked pairs — the
+    # chain's left-to-right order IS the strength order the spine built, so
+    # the item EARLIER (left) beats the later
+    asked = set(ask_order)
+    license_classes: dict[tuple[str, str], Literal["counted", "closure-licensed", "verify-sampled"]] = {}
+    for scheduled in schedule_pairs(ids):
+        pair = (scheduled.item_a, scheduled.item_b)
+        if pair in asked:
+            license_classes[pair] = "counted"
+        elif pair[0] in chain and pair[1] in chain:
+            license_classes[pair] = "closure-licensed"
+    # the s-draw: the closure-licensed pairs id-sorted, the Fisher-Yates
+    # permutation driven by random.Random over the signature's own seed
+    closure_licensed = sorted(pair for pair, license in license_classes.items() if license == "closure-licensed")
+    random.Random(seed).shuffle(closure_licensed)
+    sampled = frozenset(closure_licensed[: policy.s])
+    for pair in sampled:
+        license_classes[pair] = "verify-sampled"
+    # the contradiction loop: each sampled pair's counted verdict vs its closure
+    # license — the UNANIMOUS OPPOSITE withdraws the POISONED CLUSTER (the closure
+    # licenses whose chain path crosses the contradicted pair, the affected pairs
+    # re-entering the ask-set, their license re-classified "counted"); a SPLIT
+    # CELL (the counted verdict a tie) excluded-and-reported, never silent
+    re_asks: list[tuple[str, str]] = []
+    split_cells: list[tuple[str, str]] = []
+    position = {item: slot for slot, item in enumerate(chain)}
+    for pair in sorted(sampled):
+        verdict = _counted_majority(pair, vote_log)
+        if verdict is None:
+            carries = any(
+                (cast("tuple[str, str]", record["pair"])[0], cast("tuple[str, str]", record["pair"])[1]) == pair
+                or (cast("tuple[str, str]", record["pair"])[1], cast("tuple[str, str]", record["pair"])[0]) == pair
+                for record in vote_log
+            )
+            if carries:
+                split_cells.append(pair)
+            continue
+        low, high = sorted((position[pair[0]], position[pair[1]]))
+        licensed = "a" if position[pair[0]] == low else "b"
+        if verdict == licensed:
+            continue
+        for skip, skip_license in sorted(license_classes.items()):
+            if skip_license != "closure-licensed":
+                continue
+            skip_low, skip_high = sorted((position[skip[0]], position[skip[1]]))
+            if skip_low <= low and skip_high >= high:
+                license_classes[skip] = "counted"
+                re_asks.append(skip)
+    # the cap enforced: counted pairs NEVER re-asked — the counted set and the
+    # re-asks disjoint (a violation the derivation's own bug, never a data condition)
+    collision = set(re_asks) & asked
+    if collision:
+        _expected = "the re-asks disjoint from the counted set (counted pairs never re-asked)"
+        _found = f"{sorted(collision)} counted yet re-entering the ask-set"
+        _next = "the cluster must draw from the closure-licensed skips alone — a derivation bug"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    return DerivedSchedule(
+        ask_order=tuple(ask_order),
+        license_classes=license_classes,
+        sampled=sampled,
+        re_asks=tuple(re_asks),
+        split_cells=tuple(split_cells),
+    )
 
 
@@ -163,5 +222,7 @@
     """
 
-    raise NotImplementedError
+    declared = {(scheduled.item_a, scheduled.item_b) for scheduled in schedule_pairs(ids)}
+    served = schedule.ask_order + schedule.re_asks
+    return all(pair in declared for pair in served)
 
 
@@ -182,2 +243,31 @@
     """
-    raise NotImplementedError
+    if not isinstance(policy, AskPolicy):
+        _expected = "an AskPolicy value"
+        _found = type(policy).__name__
+        _next = "construct the policy at the register surface"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if policy.kind != "binary-insertion-spine":
+        _expected = "kind exactly 'binary-insertion-spine'"
+        _found = f"kind {policy.kind!r}"
+        _next = "re-register the run's ask_policy at the spine's kind"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.s) is not int or policy.s < 1:
+        _expected = "s an int >= 1"
+        _found = f"s {policy.s!r}"
+        _next = "re-register the run's ask_policy with the draw count s >= 1"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.seed) is not int:
+        _expected = "seed an int"
+        _found = f"seed {policy.seed!r}"
+        _next = "re-register the run's ask_policy with an integer seed"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.manifest_order) is not tuple or len(policy.manifest_order) != len(set(policy.manifest_order)):
+        _expected = "manifest_order a tuple of ids, each id once (len and set equal)"
+        _found = f"manifest_order {policy.manifest_order!r}"
+        _next = "re-register the run's ask_policy at the manifest's payload order"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
```
## Reported by togo — 2026-11-29T23:54:17Z

PIECE 7 rev 2: the tail hunk regenerated at the file's exact line numbers

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -17,4 +17,7 @@
 from dataclasses import dataclass
+import random
 from typing import TYPE_CHECKING, cast
 
+from prioritree.scheduler import schedule_pairs
+
 if TYPE_CHECKING:
@@ -106,14 +106,70 @@
             else:
                 lo = mid + 1
         chain.insert(lo, item)
-    # the license classes, the s-draw, the contradiction loop — the later pieces of this authoring
-    return DerivedSchedule(
-        ask_order=tuple(ask_order),
-        license_classes={},
-        sampled=frozenset(),
-        re_asks=(),
-        split_cells=(),
-    )
+    # the licenses: the settled chain licenses the never-asked pairs — the
+    # chain's left-to-right order IS the strength order the spine built, so
+    # the item EARLIER (left) beats the later
+    asked = set(ask_order)
+    license_classes: dict[tuple[str, str], Literal["counted", "closure-licensed", "verify-sampled"]] = {}
+    for scheduled in schedule_pairs(ids):
+        pair = (scheduled.item_a, scheduled.item_b)
+        if pair in asked:
+            license_classes[pair] = "counted"
+        elif pair[0] in chain and pair[1] in chain:
+            license_classes[pair] = "closure-licensed"
+    # the s-draw: the closure-licensed pairs id-sorted, the Fisher-Yates
+    # permutation driven by random.Random over the signature's own seed
+    closure_licensed = sorted(pair for pair, license in license_classes.items() if license == "closure-licensed")
+    random.Random(seed).shuffle(closure_licensed)
+    sampled = frozenset(closure_licensed[: policy.s])
+    for pair in sampled:
+        license_classes[pair] = "verify-sampled"
+    # the contradiction loop: each sampled pair's counted verdict vs its closure
+    # license — the UNANIMOUS OPPOSITE withdraws the POISONED CLUSTER (the closure
+    # licenses whose chain path crosses the contradicted pair, the affected pairs
+    # re-entering the ask-set, their license re-classified "counted"); a SPLIT
+    # CELL (the counted verdict a tie) excluded-and-reported, never silent
+    re_asks: list[tuple[str, str]] = []
+    split_cells: list[tuple[str, str]] = []
+    position = {item: slot for slot, item in enumerate(chain)}
+    for pair in sorted(sampled):
+        verdict = _counted_majority(pair, vote_log)
+        if verdict is None:
+            carries = any(
+                (cast("tuple[str, str]", record["pair"])[0], cast("tuple[str, str]", record["pair"])[1]) == pair
+                or (cast("tuple[str, str]", record["pair"])[1], cast("tuple[str, str]", record["pair"])[0]) == pair
+                for record in vote_log
+            )
+            if carries:
+                split_cells.append(pair)
+            continue
+        low, high = sorted((position[pair[0]], position[pair[1]]))
+        licensed = "a" if position[pair[0]] == low else "b"
+        if verdict == licensed:
+            continue
+        for skip, skip_license in sorted(license_classes.items()):
+            if skip_license != "closure-licensed":
+                continue
+            skip_low, skip_high = sorted((position[skip[0]], position[skip[1]]))
+            if skip_low <= low and skip_high >= high:
+                license_classes[skip] = "counted"
+                re_asks.append(skip)
+    # the cap enforced: counted pairs NEVER re-asked — the counted set and the
+    # re-asks disjoint (a violation the derivation's own bug, never a data condition)
+    collision = set(re_asks) & asked
+    if collision:
+        _expected = "the re-asks disjoint from the counted set (counted pairs never re-asked)"
+        _found = f"{sorted(collision)} counted yet re-entering the ask-set"
+        _next = "the cluster must draw from the closure-licensed skips alone — a derivation bug"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    return DerivedSchedule(
+        ask_order=tuple(ask_order),
+        license_classes=license_classes,
+        sampled=sampled,
+        re_asks=tuple(re_asks),
+        split_cells=tuple(split_cells),
+    )
 
 
 def _counted_majority(pair: tuple[str, str], vote_log: Sequence[Mapping[str, object]]) -> str | None:
@@ -163,7 +223,10 @@
     Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
     """
-    raise NotImplementedError
+    declared = {(scheduled.item_a, scheduled.item_b) for scheduled in schedule_pairs(ids)}
+    served = schedule.ask_order + schedule.re_asks
+    return all(pair in declared for pair in served)
 
 
 def _refuse_policy(policy: object) -> None:
@@ -180,4 +243,34 @@
     Touches: nothing on disk — a pure refusal.
     Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
     """
-    raise NotImplementedError
+    if not isinstance(policy, AskPolicy):
+        _expected = "an AskPolicy value"
+        _found = type(policy).__name__
+        _next = "construct the policy at the register surface"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if policy.kind != "binary-insertion-spine":
+        _expected = "kind exactly 'binary-insertion-spine'"
+        _found = f"kind {policy.kind!r}"
+        _next = "re-register the run's ask_policy at the spine's kind"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.s) is not int or policy.s < 1:
+        _expected = "s an int >= 1"
+        _found = f"s {policy.s!r}"
+        _next = "re-register the run's ask_policy with the draw count s >= 1"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.seed) is not int:
+        _expected = "seed an int"
+        _found = f"seed {policy.seed!r}"
+        _next = "re-register the run's ask_policy with an integer seed"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.manifest_order) is not tuple or len(policy.manifest_order) != len(set(policy.manifest_order)):
+        _expected = "manifest_order a tuple of ids, each id once (len and set equal)"
+        _found = f"manifest_order {policy.manifest_order!r}"
+        _next = "re-register the run's ask_policy at the manifest's payload order"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
```
## Reported by togo — 2026-11-29T23:55:04Z

PIECE 7 rev 3 (superseding rev 2's mis-counts): the tail hunk regenerated at the file's exact line numbers — the imports hunk's +3 shift carried into every new-side start, the trailing context copied byte-exact from the file's true lines 117-119.

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -17,4 +17,7 @@
 from dataclasses import dataclass
+import random
 from typing import TYPE_CHECKING, cast
 
+from prioritree.scheduler import schedule_pairs
+
 if TYPE_CHECKING:
@@ -106,14 +109,70 @@
             else:
                 lo = mid + 1
         chain.insert(lo, item)
-    # the license classes, the s-draw, the contradiction loop — the later pieces of this authoring
-    return DerivedSchedule(
-        ask_order=tuple(ask_order),
-        license_classes={},
-        sampled=frozenset(),
-        re_asks=(),
-        split_cells=(),
-    )
+    # the licenses: the settled chain licenses the never-asked pairs — the
+    # chain's left-to-right order IS the strength order the spine built, so
+    # the item EARLIER (left) beats the later
+    asked = set(ask_order)
+    license_classes: dict[tuple[str, str], Literal["counted", "closure-licensed", "verify-sampled"]] = {}
+    for scheduled in schedule_pairs(ids):
+        pair = (scheduled.item_a, scheduled.item_b)
+        if pair in asked:
+            license_classes[pair] = "counted"
+        elif pair[0] in chain and pair[1] in chain:
+            license_classes[pair] = "closure-licensed"
+    # the s-draw: the closure-licensed pairs id-sorted, the Fisher-Yates
+    # permutation driven by random.Random over the signature's own seed
+    closure_licensed = sorted(pair for pair, license in license_classes.items() if license == "closure-licensed")
+    random.Random(seed).shuffle(closure_licensed)
+    sampled = frozenset(closure_licensed[: policy.s])
+    for pair in sampled:
+        license_classes[pair] = "verify-sampled"
+    # the contradiction loop: each sampled pair's counted verdict vs its closure
+    # license — the UNANIMOUS OPPOSITE withdraws the POISONED CLUSTER (the closure
+    # licenses whose chain path crosses the contradicted pair, the affected pairs
+    # re-entering the ask-set, their license re-classified "counted"); a SPLIT
+    # CELL (the counted verdict a tie) excluded-and-reported, never silent
+    re_asks: list[tuple[str, str]] = []
+    split_cells: list[tuple[str, str]] = []
+    position = {item: slot for slot, item in enumerate(chain)}
+    for pair in sorted(sampled):
+        verdict = _counted_majority(pair, vote_log)
+        if verdict is None:
+            carries = any(
+                (cast("tuple[str, str]", record["pair"])[0], cast("tuple[str, str]", record["pair"])[1]) == pair
+                or (cast("tuple[str, str]", record["pair"])[1], cast("tuple[str, str]", record["pair"])[0]) == pair
+                for record in vote_log
+            )
+            if carries:
+                split_cells.append(pair)
+            continue
+        low, high = sorted((position[pair[0]], position[pair[1]]))
+        licensed = "a" if position[pair[0]] == low else "b"
+        if verdict == licensed:
+            continue
+        for skip, skip_license in sorted(license_classes.items()):
+            if skip_license != "closure-licensed":
+                continue
+            skip_low, skip_high = sorted((position[skip[0]], position[skip[1]]))
+            if skip_low <= low and skip_high >= high:
+                license_classes[skip] = "counted"
+                re_asks.append(skip)
+    # the cap enforced: counted pairs NEVER re-asked — the counted set and the
+    # re-asks disjoint (a violation the derivation's own bug, never a data condition)
+    collision = set(re_asks) & asked
+    if collision:
+        _expected = "the re-asks disjoint from the counted set (counted pairs never re-asked)"
+        _found = f"{sorted(collision)} counted yet re-entering the ask-set"
+        _next = "the cluster must draw from the closure-licensed skips alone — a derivation bug"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    return DerivedSchedule(
+        ask_order=tuple(ask_order),
+        license_classes=license_classes,
+        sampled=sampled,
+        re_asks=tuple(re_asks),
+        split_cells=tuple(split_cells),
+    )
 
 def _counted_majority(pair: tuple[str, str], vote_log: Sequence[Mapping[str, object]]) -> str | None:
     """Count the pair's weighted majority — the superseded excluded, the citing counted.
@@ -163,6 +222,8 @@
     Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
     """
-    raise NotImplementedError
+    declared = {(scheduled.item_a, scheduled.item_b) for scheduled in schedule_pairs(ids)}
+    served = schedule.ask_order + schedule.re_asks
+    return all(pair in declared for pair in served)
 
 
 def _refuse_policy(policy: object) -> None:
@@ -180,4 +241,33 @@
     Touches: nothing on disk — a pure refusal.
     Provenance: the decision-optimization effort, packet build/pilot, route prioritree-decision-optimization.
     """
-    raise NotImplementedError
+    if not isinstance(policy, AskPolicy):
+        _expected = "an AskPolicy value"
+        _found = type(policy).__name__
+        _next = "construct the policy at the register surface"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if policy.kind != "binary-insertion-spine":
+        _expected = "kind exactly 'binary-insertion-spine'"
+        _found = f"kind {policy.kind!r}"
+        _next = "re-register the run's ask_policy at the spine's kind"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.s) is not int or policy.s < 1:
+        _expected = "s an int >= 1"
+        _found = f"s {policy.s!r}"
+        _next = "re-register the run's ask_policy with the draw count s >= 1"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.seed) is not int:
+        _expected = "seed an int"
+        _found = f"seed {policy.seed!r}"
+        _next = "re-register the run's ask_policy with an integer seed"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.manifest_order) is not tuple or len(policy.manifest_order) != len(set(policy.manifest_order)):
+        _expected = "manifest_order a tuple of ids, each id once (len and set equal)"
+        _found = f"manifest_order {policy.manifest_order!r}"
+        _next = "re-register the run's ask_policy at the manifest's payload order"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
```
## Reported by togo — 2026-11-30T00:21:19Z

PIECE 8: the polish — the findings fixed, the S311 ruled: the enumeration at the file's whole bytes (this seat's own instruments — the read of the ruled config, the tree's clean forms as the calibration, the apply's findings the given seed): I001 the import block at :17-19 (`import random` below the from-imports; the tree's clean form is straight-imports-first — acceptance.py:32 and budget_curve.py:43 the precedents), A001 the `license` shadow at :125, S311 the seeded draw at :126, TRY004 the type-shape's ValueError at :249 and the same class's kin at :261/:267/:273 (the `type() is not` guards raising ValueError), C901 derive's one-body complexity (16 past the bar 10 — the count method calibrated exactly on web.py's ruled 11 at ten branch constructs), PLR0915 the one-body statement count (56 past the bar 50 — the calculate.py engine's own PLR0915 row the precedent), ARG001 NOT firing (the seed consumed at the draw :126; every argument live at all four functions), PLR1711 not firing (the trailing `return None` shape clean by refusal_record.py:200's precedent), pyright strict clean (0/0/0) — the fixes in one patch, two files: the `kind` rename (A001), the imports reordered (I001), the grammar refusals split TypeError-for-type-shape/ValueError-for-value-shape with the two mixed conditions split per facet and the Refuses-when field teaching the class law (TRY004 — the tree's idiom deciding: no TypeError precedent contradicted anywhere in src, the family classes policing the stranger-facing surfaces untouched, the pure-value modules' ValueError guards the VALUE shape's own precedent), and the ruled per-file-ignores row ["S311", "C901", "PLR0915"] (the tree's form for the ruled shape's own complexity: the acceptance.py/budget_curve.py S311 + web.py C901 + calculate.py PLR0915 precedents re-carried at the derivation tier, every reason named in the ruling comment; the rework alternative named and refused — it would thin the one-body legibility the design synthesis ruled).

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -15,7 +15,7 @@
 from __future__ import annotations
 
+import random
 from dataclasses import dataclass
-import random
 from typing import TYPE_CHECKING, cast
 
 from prioritree.scheduler import schedule_pairs
@@ -122,7 +122,7 @@
             license_classes[pair] = "closure-licensed"
     # the s-draw: the closure-licensed pairs id-sorted, the Fisher-Yates
     # permutation driven by random.Random over the signature's own seed
-    closure_licensed = sorted(pair for pair, license in license_classes.items() if license == "closure-licensed")
+    closure_licensed = sorted(pair for pair, kind in license_classes.items() if kind == "closure-licensed")
     random.Random(seed).shuffle(closure_licensed)
     sampled = frozenset(closure_licensed[: policy.s])
     for pair in sampled:
@@ -234,40 +234,55 @@
     wrong shape refuses ThreePart-shaped (expected / found /
     next-action) — the three checks land at the later pieces of this
     authoring.
-    Refuses when: the policy's grammar is wrong — the wrong kind, s not
-    an int >= 1, seed not an int (the three-part refusal form).
+    Refuses when: the policy's grammar is wrong — the wrong shape by
+    TYPE raises TypeError (not an AskPolicy, s or seed not an int,
+    manifest_order not a tuple), the wrong shape by VALUE raises
+    ValueError (the kind, s < 1, a duplicate id) — every refusal
+    three-part (expected / found / next-action).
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
-        raise ValueError(_message)
+        raise TypeError(_message)
     if policy.kind != "binary-insertion-spine":
         _expected = "kind exactly 'binary-insertion-spine'"
         _found = f"kind {policy.kind!r}"
         _next = "re-register the run's ask_policy at the spine's kind"
         _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
         raise ValueError(_message)
-    if type(policy.s) is not int or policy.s < 1:
-        _expected = "s an int >= 1"
-        _found = f"s {policy.s!r}"
-        _next = "re-register the run's ask_policy with the draw count s >= 1"
-        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
-        raise ValueError(_message)
-    if type(policy.seed) is not int:
-        _expected = "seed an int"
-        _found = f"seed {policy.seed!r}"
-        _next = "re-register the run's ask_policy with an integer seed"
-        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
-        raise ValueError(_message)
-    if type(policy.manifest_order) is not tuple or len(policy.manifest_order) != len(set(policy.manifest_order)):
-        _expected = "manifest_order a tuple of ids, each id once (len and set equal)"
-        _found = f"manifest_order {policy.manifest_order!r}"
-        _next = "re-register the run's ask_policy at the manifest's payload order"
-        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
-        raise ValueError(_message)
+    if type(policy.s) is not int:
+        _expected = "s an int"
+        _found = f"s {policy.s!r}"
+        _next = "re-register the run's ask_policy with the draw count s an int"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise TypeError(_message)
+    if policy.s < 1:
+        _expected = "s an int >= 1"
+        _found = f"s {policy.s!r}"
+        _next = "re-register the run's ask_policy with the draw count s >= 1"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.seed) is not int:
+        _expected = "seed an int"
+        _found = f"seed {policy.seed!r}"
+        _next = "re-register the run's ask_policy with an integer seed"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise TypeError(_message)
+    if type(policy.manifest_order) is not tuple:
+        _expected = "manifest_order a tuple of ids"
+        _found = f"manifest_order {policy.manifest_order!r}"
+        _next = "re-register the run's ask_policy at the manifest's payload order"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise TypeError(_message)
+    if len(policy.manifest_order) != len(set(policy.manifest_order)):
+        _expected = "each id once (len and set equal)"
+        _found = f"manifest_order {policy.manifest_order!r}"
+        _next = "re-register the run's ask_policy at the manifest's payload order, each id once"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -272,6 +272,17 @@
 # stands, the lazy restructure the root cure (earned-later). The ignore IS the ruling,
 # named per this one file — never a global.
 "tests/conftest.py" = ["F401"]
 
+# RULING (the pilot brief §1 + G-PILOT-BRIEF approved 2026-11-29, the composed set's ruled one-body form —
+# the design synthesis reports/synthesize/decision-design.md at G-DECISION-DESIGN): S311 — the derivation's ONE
+# random.Random(seed) instance is the s-draw's ruled reproducibility seam (the seed IS the input: the same seed
+# always yields the same permutation — a SEEDED SIMULATION, stdlib-reproducible, private state, never a
+# cryptographic surface; the acceptance.py/budget_curve.py S311 precedent re-carried at the derivation tier).
+# C901 + PLR0915 — derive's complexity (16 past the rule's 10) and statement count (56 past the rule's 50) ARE
+# the composed set's one-body whole (the spine, the licenses, the draw, and the loop one pure set-keyed body —
+# "the derivation IS the record's legibility"; the web.py C901 + the calculate.py PLR0915 rulings the precedents
+# re-carried at the derivation tier — the one-body legibility the design ruled). The ignores ARE the rulings, named.
+"src/prioritree/derivation.py" = ["S311", "C901", "PLR0915"]
 
 [tool.ruff.format]
 quote-style = "double"
```
## Reported by togo — 2026-11-30T00:28:56Z

PIECE 8 rev 2: the pyproject hunk's counts corrected

```diff
--- a/src/prioritree/derivation.py
+++ b/src/prioritree/derivation.py
@@ -15,7 +15,7 @@
 from __future__ import annotations
 
+import random
 from dataclasses import dataclass
-import random
 from typing import TYPE_CHECKING, cast
 
 from prioritree.scheduler import schedule_pairs
@@ -122,7 +122,7 @@
             license_classes[pair] = "closure-licensed"
     # the s-draw: the closure-licensed pairs id-sorted, the Fisher-Yates
     # permutation driven by random.Random over the signature's own seed
-    closure_licensed = sorted(pair for pair, license in license_classes.items() if license == "closure-licensed")
+    closure_licensed = sorted(pair for pair, kind in license_classes.items() if kind == "closure-licensed")
     random.Random(seed).shuffle(closure_licensed)
     sampled = frozenset(closure_licensed[: policy.s])
     for pair in sampled:
@@ -234,40 +234,55 @@
     wrong shape refuses ThreePart-shaped (expected / found /
     next-action) — the three checks land at the later pieces of this
     authoring.
-    Refuses when: the policy's grammar is wrong — the wrong kind, s not
-    an int >= 1, seed not an int (the three-part refusal form).
+    Refuses when: the policy's grammar is wrong — the wrong shape by
+    TYPE raises TypeError (not an AskPolicy, s or seed not an int,
+    manifest_order not a tuple), the wrong shape by VALUE raises
+    ValueError (the kind, s < 1, a duplicate id) — every refusal
+    three-part (expected / found / next-action).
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
-        raise ValueError(_message)
+        raise TypeError(_message)
     if policy.kind != "binary-insertion-spine":
         _expected = "kind exactly 'binary-insertion-spine'"
         _found = f"kind {policy.kind!r}"
         _next = "re-register the run's ask_policy at the spine's kind"
         _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
         raise ValueError(_message)
-    if type(policy.s) is not int or policy.s < 1:
-        _expected = "s an int >= 1"
-        _found = f"s {policy.s!r}"
-        _next = "re-register the run's ask_policy with the draw count s >= 1"
-        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
-        raise ValueError(_message)
-    if type(policy.seed) is not int:
-        _expected = "seed an int"
-        _found = f"seed {policy.seed!r}"
-        _next = "re-register the run's ask_policy with an integer seed"
-        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
-        raise ValueError(_message)
-    if type(policy.manifest_order) is not tuple or len(policy.manifest_order) != len(set(policy.manifest_order)):
-        _expected = "manifest_order a tuple of ids, each id once (len and set equal)"
-        _found = f"manifest_order {policy.manifest_order!r}"
-        _next = "re-register the run's ask_policy at the manifest's payload order"
-        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
-        raise ValueError(_message)
+    if type(policy.s) is not int:
+        _expected = "s an int"
+        _found = f"s {policy.s!r}"
+        _next = "re-register the run's ask_policy with the draw count s an int"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise TypeError(_message)
+    if policy.s < 1:
+        _expected = "s an int >= 1"
+        _found = f"s {policy.s!r}"
+        _next = "re-register the run's ask_policy with the draw count s >= 1"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
+    if type(policy.seed) is not int:
+        _expected = "seed an int"
+        _found = f"seed {policy.seed!r}"
+        _next = "re-register the run's ask_policy with an integer seed"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise TypeError(_message)
+    if type(policy.manifest_order) is not tuple:
+        _expected = "manifest_order a tuple of ids"
+        _found = f"manifest_order {policy.manifest_order!r}"
+        _next = "re-register the run's ask_policy at the manifest's payload order"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise TypeError(_message)
+    if len(policy.manifest_order) != len(set(policy.manifest_order)):
+        _expected = "each id once (len and set equal)"
+        _found = f"manifest_order {policy.manifest_order!r}"
+        _next = "re-register the run's ask_policy at the manifest's payload order, each id once"
+        _message = f"refused — expected: {_expected} | found: {_found} | next: {_next}"
+        raise ValueError(_message)
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -272,7 +272,17 @@
 # stands, the lazy restructure the root cure (earned-later). The ignore IS the ruling,
 # named per this one file — never a global.
 "tests/conftest.py" = ["F401"]
 
+# RULING (the pilot brief §1 + G-PILOT-BRIEF approved 2026-11-29, the composed set's ruled one-body form —
+# the design synthesis reports/synthesize/decision-design.md at G-DECISION-DESIGN): S311 — the derivation's ONE
+# random.Random(seed) instance is the s-draw's ruled reproducibility seam (the seed IS the input: the same seed
+# always yields the same permutation — a SEEDED SIMULATION, stdlib-reproducible, private state, never a
+# cryptographic surface; the acceptance.py/budget_curve.py S311 precedent re-carried at the derivation tier).
+# C901 + PLR0915 — derive's complexity (16 past the rule's 10) and statement count (56 past the rule's 50) ARE
+# the composed set's one-body whole (the spine, the licenses, the draw, and the loop one pure set-keyed body —
+# "the derivation IS the record's legibility"; the web.py C901 + the calculate.py PLR0915 rulings the precedents
+# re-carried at the derivation tier — the one-body legibility the design ruled). The ignores ARE the rulings, named.
+"src/prioritree/derivation.py" = ["S311", "C901", "PLR0915"]
 
 [tool.ruff.format]
 quote-style = "double"
```
## Reported by togo — 2026-11-30T00:49:57Z

PIECE 9: the test file's polish — the docstring capital (D403, :22's `log` → `Log`) and the two trailing commas (COM812, :200's and :243's `}` → `},`) fixed in the one modify-hunk below, its context and counts at the file's true bytes (19,228 → 19,228 — three one-line modifications, no insertions, no deletions); the pyright "unused import `served_subset_declared`" NAMED NOT ON THE DISK: the symbol is called at :257 (arc 7's live, passing assert — PIECE 6's own authored line, beyond brief §5 arc 7's ruled shape, the invariant's ruled home being §5 arc 9 at test_tally.py), the suite 7/7 green at this seat's own pytest run this session, so removing the import alone would NameError the arc — the import KEPT, the de-scope (arc 7 shedding :256-257 with the import) the collaborator's call, named here never decided (hypothesis: the finding's source a run against the PIECE-5 intermediate, arcs 1-4, where the import truly sat unused); this seat's own whole-file sweep names no other finding — E501/I001/F401/D400/D415/W291/W293 all clean at the ruled config (line-length 120, select ALL, tests/**'s S101+PLR2004 ignores), the :15 Sequence import the test_tally.py:14 clean idiom.

```diff
--- a/tests/test_derivation.py
+++ b/tests/test_derivation.py
@@ -19,228 +19,228 @@
 
 
 def _log(pairs_and_verdicts: Sequence[tuple[tuple[str, str], str]]) -> list[dict[str, object]]:
-    """log the synthetic vote-log records — the votes.py-shaped dicts the arcs share.
+    """Log the synthetic vote-log records — the votes.py-shaped dicts the arcs share.
 
     Purpose: build the synthetic vote records inline — one record per
     (pair, verdict) carry, the votes.py field shape (vote_id, run_id,
     pair, winner, comparator_id, comparator_class, notes, supersedes)
     exactly as derivation's _counted_majority reads them: the pair
     canonical, the winner the positional verdict, the supersedes None,
     the vote_id mint-order unique per record.
     Refuses when: never — a test builder; the arcs assert, never gate.
     Re-run: deterministic — the mint order the input's own order.
     Touches: nothing — the records live in memory alone.
     Provenance: the decision-optimization effort, packet build/pilot.
     """
     return [
         {
             "vote_id": f"VOTE-{position:04d}",
             "run_id": "synthetic",
             "pair": pair,
             "winner": verdict,
             "comparator_id": f"comparator-{position:04d}",
             "comparator_class": "human",
             "notes": None,
             "supersedes": None,
         }
         for position, (pair, verdict) in enumerate(pairs_and_verdicts, start=1)
     ]
 
 
 def test_derive_is_deterministic() -> None:
     """The same (ids, seed, policy, vote_log) twice — the equal DerivedSchedule."""
     ids = frozenset({"a", "b", "c", "d"})
     policy = AskPolicy(
         kind="binary-insertion-spine",
         s=1,
         seed=7,
         manifest_order=("a", "b", "c", "d"),
     )
     vote_log = _log([
         (("a", "b"), "prefer-b"),
         (("a", "c"), "prefer-b"),
         (("b", "c"), "prefer-b"),
         (("b", "d"), "prefer-b"),
         (("c", "d"), "prefer-b"),
     ])
     first: DerivedSchedule = derive(ids, 7, policy, vote_log)
     second: DerivedSchedule = derive(ids, 7, policy, vote_log)
     assert first == second
 
 
 def test_derive_is_set_keyed() -> None:
     """The same id SET at two manifest orders — the same class and sample SETS."""
     ids = frozenset({"a", "b", "c", "d"})
     forward = AskPolicy(
         kind="binary-insertion-spine",
         s=1,
         seed=7,
         manifest_order=("a", "b", "c", "d"),
     )
     reverse = AskPolicy(
         kind="binary-insertion-spine",
         s=1,
         seed=7,
         manifest_order=("d", "c", "b", "a"),
     )
     vote_log = _log([
         (("a", "b"), "prefer-b"),
         (("a", "c"), "prefer-b"),
         (("b", "c"), "prefer-b"),
         (("b", "d"), "prefer-b"),
         (("c", "d"), "prefer-b"),
     ])
     first = derive(ids, 7, forward, vote_log)
     second = derive(ids, 7, reverse, vote_log)
     # the ask_order may differ — the SETS never
     assert set(first.ask_order) == set(second.ask_order)
     assert first.license_classes == second.license_classes
     assert first.sampled == second.sampled
 
 
 def test_spine_ask_count_n4() -> None:
     """n=4 at the consistent log — exactly 5 spine asks (1 + 2 + 2)."""
     ids = frozenset({"a", "b", "c", "d"})
     policy = AskPolicy(
         kind="binary-insertion-spine",
         s=1,
         seed=7,
         manifest_order=("a", "b", "c", "d"),
     )
     # the known chain d > c > b > a (every probe's new item the winner,
     # every binary search its full depth): 0 + 1 + 2 + 2 = 5 asks exactly
     vote_log = _log([
         (("a", "b"), "prefer-b"),
         (("a", "c"), "prefer-b"),
         (("b", "c"), "prefer-b"),
         (("b", "d"), "prefer-b"),
         (("c", "d"), "prefer-b"),
     ])
     schedule = derive(ids, 7, policy, vote_log)
     assert len(schedule.ask_order) == 5
 
 
 def test_spine_ask_count_n13() -> None:
     """n=13 at the consistent log — exactly 37 spine asks (the worst case)."""
     ids = frozenset(f"i{number:02d}" for number in range(1, 14))
     policy = AskPolicy(
         kind="binary-insertion-spine",
         s=10,
         seed=11,
         manifest_order=tuple(sorted(ids)),
     )
     # the same adversarial truth at the lived n: every canonical pair's
     # lex-later item the stronger (prefer-b) — the chain settles to the
     # reverse-sorted order, every insertion its full depth, the sum
     # ceil(log2(k)) over k = 2..13 exactly 37
     vote_log = _log([(pair, "prefer-b") for pair in combinations(sorted(ids), 2)])
     schedule = derive(ids, 11, policy, vote_log)
     assert len(schedule.ask_order) == 37
 
 
 def test_sample_draw_seed_reproducible() -> None:
     """The same seed the same sampled set; a different seed a different draw over the licensed set."""
     ids = frozenset({"a", "b", "c", "d"})
     # the shallow chain a > b > c > d (every probe the settled item's win): 4 spine
     # asks, the licensed skips exactly {("a", "c"), ("a", "d")} — the licensed set
     # the seed never touches, stable at both seeds
     vote_log = _log([
         (("a", "b"), "prefer-a"),
         (("b", "c"), "prefer-a"),
         (("b", "d"), "prefer-a"),
         (("c", "d"), "prefer-a"),
     ])
     licensed = {("a", "c"), ("a", "d")}
     seed_seven = AskPolicy(
         kind="binary-insertion-spine",
         s=1,
         seed=7,
         manifest_order=("a", "b", "c", "d"),
     )
     seed_eight = AskPolicy(
         kind="binary-insertion-spine",
         s=1,
         seed=8,
         manifest_order=("a", "b", "c", "d"),
     )
     first = derive(ids, 7, seed_seven, vote_log)
     second = derive(ids, 7, seed_seven, vote_log)
     third = derive(ids, 8, seed_eight, vote_log)
     # the same seed — the same sampled set (the draw's replay law)
     assert first.sampled == second.sampled
     # a different seed — a different draw over the same licensed set
     assert first.sampled != third.sampled
     assert first.sampled <= licensed
     assert third.sampled <= licensed
 
 
 def test_contradiction_withdraws_cluster() -> None:
     """A sampled pair's unanimous opposite verdict — the poisoned cluster withdrawn, never silent."""
     ids = frozenset({"a", "b", "c", "d"})
     # the spine's truth a > b > c > d (4 asks) puts item-a ("a") above
     # item-b ("c") at the licensed skip ("a", "c"); the sampled pair's counted
     # votes say the opposite UNANIMOUSLY — both classes, one winner ("c")
     vote_log = _log([
         (("a", "b"), "prefer-a"),
         (("b", "c"), "prefer-a"),
         (("b", "d"), "prefer-a"),
         (("c", "d"), "prefer-a"),
         (("a", "c"), "prefer-b"),
     ])
     vote_log.append(
         {
             "vote_id": "VOTE-9001",
             "run_id": "synthetic",
             "pair": ("a", "c"),
             "winner": "prefer-b",
             "comparator_id": "llm-judge",
             "comparator_class": "llm",
             "notes": None,
             "supersedes": None,
-        }
+        },
     )
     policy = AskPolicy(
         kind="binary-insertion-spine",
         s=1,
         seed=7,
         manifest_order=("a", "b", "c", "d"),
     )
     schedule = derive(ids, 7, policy, vote_log)
     # seed 7 draws ("a", "c") — the verify-sample carrying the contradiction
     assert schedule.license_classes[("a", "c")] == "verify-sampled"
     # the poisoned cluster: ("a", "d")'s closure path crosses the contradicted
     # pair — withdrawn, the affected pair in re_asks, its license re-classified
     assert schedule.re_asks == (("a", "d"),)
     assert schedule.license_classes[("a", "d")] == "counted"
     # the contradiction reported honestly: a withdrawal, never a split — the
     # verdict unanimous, the sampled pair itself never re-entered
     assert schedule.split_cells == ()
     assert ("a", "c") not in schedule.re_asks
 
 
 def test_counted_never_reasked() -> None:
     """The counted pairs never re-asked — asks + re-asks cap at the C(n, 2) floor-min."""
     ids = frozenset({"a", "b", "c", "d"})
     # the withdrawing fixture (the cluster's one pair re-entering the ask-set):
     # the counted set and the re_asks list carry the cap's every side at n=4
     vote_log = _log([
         (("a", "b"), "prefer-a"),
         (("b", "c"), "prefer-a"),
         (("b", "d"), "prefer-a"),
         (("c", "d"), "prefer-a"),
         (("a", "c"), "prefer-b"),
     ])
     vote_log.append(
         {
             "vote_id": "VOTE-9001",
             "run_id": "synthetic",
             "pair": ("a", "c"),
             "winner": "prefer-b",
             "comparator_id": "llm-judge",
             "comparator_class": "llm",
             "notes": None,
             "supersedes": None,
-        }
+        },
     )
     policy = AskPolicy(
         kind="binary-insertion-spine",
```
## Reported by togo — 2026-11-30T15:28:00Z

PIECE 10 [LEG 2]: run_store's seventh key — the manifest's write, the loader's back-compat, the grammar

```diff
--- a/src/prioritree/run_store.py
+++ b/src/prioritree/run_store.py
@@ -323,5 +323,59 @@
     return value
 
 
+def _read_ask_policy_field(
+    line: Mapping[str, object],
+    position: int,
+    run_file: Path,
+) -> Mapping[str, object] | None:
+    """Read the manifest's ask_policy — the absent field None, the present field grammar-checked.
+
+    Purpose: the seventh key's honest read — the ABSENT field returns None
+    (the legacy six-key line's own form: the downstream legacy full-schedule
+    behavior, the additive law — every pre-key run file loads byte-identically);
+    the PRESENT field must carry its grammar whole (kind exactly
+    "binary-insertion-spine", s an int >= 1, seed an int — the _require_*
+    discipline's own field helpers reused), a malformed policy refusing
+    ThreePart-shaped naming the line (StoreRefusedError, the load refuses
+    the corrupt file whole).
+    Refuses when: the field is present but malformed — not an object, a
+    missing or mistyped member, the wrong kind, or s below 1.
+    Re-run: deterministic — the same line raises the same refusal or returns
+    the same policy.
+    Touches: nothing — a pure validation over its arguments.
+    Provenance: pilot.md §2 (the seventh key's exact shape + the loader's
+    back-compat), run-store-brief §4 triggers 3-4 (the form-check school).
+    """
+    if "ask_policy" not in line:
+        return None
+    value = line["ask_policy"]
+    if not isinstance(value, dict):
+        _expected = "the 'ask_policy' field a flat JSON object (kind, s, seed)"
+        raise StoreRefusedError(
+            expected=_expected,
+            found=f"line {position}: {value!r}",
+            next_action=_repair_path(run_file),
+        )
+    policy_object = cast("dict[str, object]", value)
+    kind_value = _require_str_field(policy_object, "kind", position, run_file)
+    if kind_value != "binary-insertion-spine":
+        _expected = "kind exactly 'binary-insertion-spine'"
+        raise StoreRefusedError(
+            expected=_expected,
+            found=f"line {position}: kind got {kind_value!r}",
+            next_action=_repair_path(run_file),
+        )
+    s_value = _require_int_field(policy_object, "s", position, run_file)
+    if s_value < 1:
+        _expected = "s an int >= 1"
+        raise StoreRefusedError(
+            expected=_expected,
+            found=f"line {position}: s got {s_value!r}",
+            next_action=_repair_path(run_file),
+        )
+    _seed_value = _require_int_field(policy_object, "seed", position, run_file)
+    return value
+
+
 def _require_items_field(line: Mapping[str, object], position: int, run_file: Path) -> list[tuple[str, str]]:
     """Return the manifest's items as (id, label) pairs, payload order preserved.
@@ -582,9 +636,10 @@
     @classmethod
     def register(
         cls,
         store_home: Path,
         items: Sequence[Sequence[str] | ItemRow],
         operator: OperatorDeclaration,
         quorum: int = 1,
+        ask_policy: Mapping[str, object] | None = None,
     ) -> Persist:
         """Register the run at the door and write its manifest line.
@@ -616,18 +671,20 @@
         persist = cls(session, run_id, run_file, manifest)
         manifest_line = {
             "kind": _KIND_MANIFEST,
             "run_id": manifest.run_id,
             "items": [[row.id, row.label] for row in manifest.items],
             "operator": {
                 "id": manifest.operator.id,
                 "question": manifest.operator.question,
                 "verdicts": sorted(manifest.operator.verdicts),
             },
             "quorum": manifest.quorum,
             "registered_at": manifest.registered_at,
         }
+        if ask_policy is not None:
+            manifest_line["ask_policy"] = ask_policy
         persist._append_line(
             manifest_line,
             expected="the manifest line durable on disk at register_run's return (the single write, once)",
         )
         return persist
@@ -707,4 +764,5 @@
         manifest_line = lines[0]
         manifest_position = 1
+        _ask_policy = _read_ask_policy_field(manifest_line, manifest_position, run_file)
         manifest_run_id = _require_str_field(manifest_line, "run_id", manifest_position, run_file)
         manifest_items = _require_items_field(manifest_line, manifest_position, run_file)
```
## Reported by togo — 2026-11-30T15:37:05Z

PIECE 10 rev 2 [LEG 2]: regenerated at the file's true bytes

```diff
--- a/src/prioritree/run_store.py
+++ b/src/prioritree/run_store.py
@@ -324,5 +324,59 @@
     return value
 
 
+def _read_ask_policy_field(
+    line: Mapping[str, object],
+    position: int,
+    run_file: Path,
+) -> Mapping[str, object] | None:
+    """Read the manifest's ask_policy — the absent field None, the present field grammar-checked.
+
+    Purpose: the seventh key's honest read — the ABSENT field returns None
+    (the legacy six-key line's own form: the downstream legacy full-schedule
+    behavior, the additive law — every pre-key run file loads byte-identically);
+    the PRESENT field must carry its grammar whole (kind exactly
+    "binary-insertion-spine", s an int >= 1, seed an int — the _require_*
+    discipline's own field helpers reused), a malformed policy refusing
+    ThreePart-shaped naming the line (StoreRefusedError, the load refuses
+    the corrupt file whole).
+    Refuses when: the field is present but malformed — not an object, a
+    missing or mistyped member, the wrong kind, or s below 1.
+    Re-run: deterministic — the same line raises the same refusal or returns
+    the same policy.
+    Touches: nothing — a pure validation over its arguments.
+    Provenance: pilot.md §2 (the seventh key's exact shape + the loader's
+    back-compat), run-store-brief §4 triggers 3-4 (the form-check school).
+    """
+    if "ask_policy" not in line:
+        return None
+    value = line["ask_policy"]
+    if not isinstance(value, dict):
+        _expected = "the 'ask_policy' field a flat JSON object (kind, s, seed)"
+        raise StoreRefusedError(
+            expected=_expected,
+            found=f"line {position}: {value!r}",
+            next_action=_repair_path(run_file),
+        )
+    policy_object = cast("dict[str, object]", value)
+    kind_value = _require_str_field(policy_object, "kind", position, run_file)
+    if kind_value != "binary-insertion-spine":
+        _expected = "kind exactly 'binary-insertion-spine'"
+        raise StoreRefusedError(
+            expected=_expected,
+            found=f"line {position}: kind got {kind_value!r}",
+            next_action=_repair_path(run_file),
+        )
+    s_value = _require_int_field(policy_object, "s", position, run_file)
+    if s_value < 1:
+        _expected = "s an int >= 1"
+        raise StoreRefusedError(
+            expected=_expected,
+            found=f"line {position}: s got {s_value!r}",
+            next_action=_repair_path(run_file),
+        )
+    _seed_value = _require_int_field(policy_object, "seed", position, run_file)
+    return value
+
+
 def _require_items_field(line: Mapping[str, object], position: int, run_file: Path) -> list[tuple[str, str]]:
     """Return the manifest's items as (id, label) pairs, payload order preserved.
@@ -582,9 +636,10 @@
     @classmethod
     def register(
         cls,
         store_home: Path,
         items: Sequence[Sequence[str] | ItemRow],
         operator: OperatorDeclaration,
         quorum: int = 1,
+        ask_policy: Mapping[str, object] | None = None,
     ) -> Persist:
         """Register the run at the door and write its manifest line.
@@ -616,18 +671,20 @@
         persist = cls(session, run_id, run_file, manifest)
         manifest_line = {
             "kind": _KIND_MANIFEST,
             "run_id": manifest.run_id,
             "items": [[row.id, row.label] for row in manifest.items],
             "operator": {
                 "id": manifest.operator.id,
                 "question": manifest.operator.question,
                 "verdicts": sorted(manifest.operator.verdicts),
             },
             "quorum": manifest.quorum,
             "registered_at": manifest.registered_at,
         }
+        if ask_policy is not None:
+            manifest_line["ask_policy"] = ask_policy
         persist._append_line(
             manifest_line,
             expected="the manifest line durable on disk at register_run's return (the single write, once)",
         )
         return persist
@@ -707,4 +764,5 @@
         manifest_line = lines[0]
         manifest_position = 1
+        _ask_policy = _read_ask_policy_field(manifest_line, manifest_position, run_file)
         manifest_run_id = _require_str_field(manifest_line, "run_id", manifest_position, run_file)
         manifest_items = _require_items_field(manifest_line, manifest_position, run_file)
```
## Reported by togo — 2026-11-30T15:43:19Z

PIECE 11 [LEG 2]: run_store's polish — the two type findings

```diff
--- a/src/prioritree/run_store.py
+++ b/src/prioritree/run_store.py
@@ -328,361 +328,361 @@
     line: Mapping[str, object],
     position: int,
     run_file: Path,
-) -> Mapping[str, object] | None:
+) -> dict[str, int | str] | None:
     """Read the manifest's ask_policy — the absent field None, the present field grammar-checked.
 
     Purpose: the seventh key's honest read — the ABSENT field returns None
     (the legacy six-key line's own form: the downstream legacy full-schedule
     behavior, the additive law — every pre-key run file loads byte-identically);
     the PRESENT field must carry its grammar whole (kind exactly
     "binary-insertion-spine", s an int >= 1, seed an int — the _require_*
     discipline's own field helpers reused), a malformed policy refusing
     ThreePart-shaped naming the line (StoreRefusedError, the load refuses
     the corrupt file whole).
     Refuses when: the field is present but malformed — not an object, a
     missing or mistyped member, the wrong kind, or s below 1.
     Re-run: deterministic — the same line raises the same refusal or returns
     the same policy.
     Touches: nothing — a pure validation over its arguments.
     Provenance: pilot.md §2 (the seventh key's exact shape + the loader's
     back-compat), run-store-brief §4 triggers 3-4 (the form-check school).
     """
     if "ask_policy" not in line:
         return None
     value = line["ask_policy"]
     if not isinstance(value, dict):
         _expected = "the 'ask_policy' field a flat JSON object (kind, s, seed)"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     policy_object = cast("dict[str, object]", value)
     kind_value = _require_str_field(policy_object, "kind", position, run_file)
     if kind_value != "binary-insertion-spine":
         _expected = "kind exactly 'binary-insertion-spine'"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: kind got {kind_value!r}",
             next_action=_repair_path(run_file),
         )
     s_value = _require_int_field(policy_object, "s", position, run_file)
     if s_value < 1:
         _expected = "s an int >= 1"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: s got {s_value!r}",
             next_action=_repair_path(run_file),
         )
-    _seed_value = _require_int_field(policy_object, "seed", position, run_file)
-    return value
+    seed_value = _require_int_field(policy_object, "seed", position, run_file)
+    return {"kind": kind_value, "s": s_value, "seed": seed_value}
 
 
 def _require_items_field(line: Mapping[str, object], position: int, run_file: Path) -> list[tuple[str, str]]:
     """Return the manifest's items as (id, label) pairs, payload order preserved.
 
     Purpose: enforce the items' wire form — a JSON array of [id, label]
     arrays, the payload order the round-trip's equality surface asserts.
     Refuses when: the field is missing, not an array, or a member is not a
     2-length array of strings (triggers 3-4).
     Re-run: deterministic.
     Touches: nothing.
     Provenance: run-store-brief §2 (items [[id, label], ...] — payload order
     preserved), §4 triggers 3-4.
     """
     if "items" not in line:
         _expected = "an 'items' field on the manifest line"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: the field is missing",
             next_action=_repair_path(run_file),
         )
     value = line["items"]
     if not isinstance(value, list):
         _expected = "the 'items' field a JSON array of [id, label] arrays"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     rows: list[tuple[str, str]] = []
     raw_rows = cast("list[object]", value)
     for slot, row in enumerate(raw_rows):
         if (
             not isinstance(row, list)
             or len(cast("list[object]", row)) != _PAIR_LENGTH
             or not isinstance(cast("list[object]", row)[0], str)
             or not isinstance(cast("list[object]", row)[1], str)
         ):
             _expected = f"items[{slot}] a 2-length JSON array of strings"
             raise StoreRefusedError(
                 expected=_expected,
                 found=f"line {position}: {row!r}",
                 next_action=_repair_path(run_file),
             )
         members = cast("list[str]", row)
         rows.append((members[0], members[1]))
     return rows
 
 
 def _require_verdicts_field(line: Mapping[str, object], position: int, run_file: Path) -> list[str]:
     """Return the operator's declared verdicts as the sorted-wire array.
 
     Purpose: enforce the verdicts' wire form — a JSON array of strings (the
     frozenset serialized SORTED for deterministic bytes, restored type-exact
     as a frozenset at the re-register; the store never constructs the frozen
     value itself — the door re-derives it).
     Refuses when: the field is missing, not an array, or a member is not a
     string (triggers 3-4).
     Re-run: deterministic.
     Touches: nothing.
     Provenance: run-store-brief §2 (the frozenset as a SORTED array on the
     wire), §4 triggers 3-4.
     """
     if "verdicts" not in line:
         _expected = "a 'verdicts' field on the operator object"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: the field is missing",
             next_action=_repair_path(run_file),
         )
     value = line["verdicts"]
     if not isinstance(value, list) or any(not isinstance(member, str) for member in cast("list[object]", value)):
         _expected = "the 'verdicts' field a JSON array of strings"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     return cast("list[str]", value)
 
 
 def _require_operator_field(line: Mapping[str, object], position: int, run_file: Path) -> dict[str, object]:
     """Return the manifest's operator object, refusing the missing or mistyped.
 
     Purpose: enforce the operator's wire form — a flat JSON object (its id,
     question, verdicts validated by their own field helpers).
     Refuses when: the field is missing or not an object (triggers 3-4).
     Re-run: deterministic.
     Touches: nothing.
     Provenance: run-store-brief §2 (operator: id, question, verdicts), §4
     triggers 3-4.
     """
     if "operator" not in line:
         _expected = "an 'operator' field on the manifest line"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: the field is missing",
             next_action=_repair_path(run_file),
         )
     value = line["operator"]
     if not isinstance(value, dict):
         _expected = "the 'operator' field a flat JSON object (id, question, verdicts)"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     return cast("dict[str, object]", value)
 
 
 def _validate_vote_line(
     line: Mapping[str, object],
     position: int,
     ground: tuple[str, frozenset[str], set[str], Mapping[str, tuple[str, str]]],
     run_file: Path,
 ) -> tuple[str, tuple[str, str], str, str, str, str | None, str | None, str]:
     """Validate one vote line against the manifest's ground, refusing the corrupt.
 
     Purpose: the pre-pass's per-line core — extract the ten grammar fields
     (the seven cast fields + the two stamps carried as data + the
     presentation_order token — the absent field the honest canonical
     default), then the six
     value triggers: the winner from the manifest's declared verdicts, the
     comparator_class from the ruled class set, the pair's ids from the
     manifest's items, the supersedes resolving to an EARLIER line's pair,
     the vote_id in mint order (VOTE-{i+1:04d} — gaps, dups, disorder all
     refused: a shifted re-mint would orphan every correction), and the
     run_id matching the manifest's; every refusal in the three-field
     grammar naming the line; the accumulated earlier_pairs consulted for
     the supersedes ground truth (an earlier line's pair, same run).
     Refuses when: any field missing or mistyped (the field helpers' own
     refusals); any value trigger violated — each raising StoreRefusedError
     before any byte rebuilds (the pre-pass's own law: the re-casts cannot
     refuse mid-rebuild).
     Re-run: deterministic — the same line against the same ground raises
     the same verdict.
     Touches: nothing — a pure validation over its arguments.
     Provenance: run-store-brief §4 (the trigger set, the pre-pass), the
     C901 extraction precedent (tally's _dominance_adjacency — the load
     restructure cure).
     """
     manifest_run_id, declared_verdicts_set, item_id_set, earlier_pairs = ground
     vote_id = _require_str_field(line, "vote_id", position, run_file)
     vote_run_id = _require_str_field(line, "run_id", position, run_file)
     pair = _require_pair_field(line, "pair", position, run_file)
     winner = _require_str_field(line, "winner", position, run_file)
     comparator_id = _require_str_field(line, "comparator_id", position, run_file)
     comparator_class = _require_str_field(line, "comparator_class", position, run_file)
     _recorded_at = _require_str_field(line, "recorded_at", position, run_file)
     notes = _require_optional_str_field(line, "notes", position, run_file)
     supersedes = _require_optional_str_field(line, "supersedes", position, run_file)
     presentation_order = _read_presentation_order_field(line, position, run_file)
     if winner not in declared_verdicts_set:
         _expected = f"a winner from the manifest's declared verdicts {sorted(declared_verdicts_set)}"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: winner got {winner!r}",
             next_action=_repair_path(run_file),
         )
     if comparator_class not in COMPARATOR_CLASSES:
         _expected = f"a comparator_class from {sorted(COMPARATOR_CLASSES)}"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: comparator_class got {comparator_class!r}",
             next_action=_repair_path(run_file),
         )
     if pair[0] not in item_id_set or pair[1] not in item_id_set:
         _expected = f"a pair of ids from the manifest's {len(item_id_set)} items"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: pair got {list(pair)!r}",
             next_action=_repair_path(run_file),
         )
     if supersedes is not None:
         target_pair = earlier_pairs.get(supersedes)
         if target_pair is None or target_pair != pair:
             _expected = "a supersedes resolving to an EARLIER vote line, same run, same pair"
             raise StoreRefusedError(
                 expected=_expected,
                 found=f"line {position}: supersedes got {supersedes!r}",
                 next_action=_repair_path(run_file),
             )
     expected_vote_id = f"{VOTE_PREFIX}{position - 1:04d}"
     if vote_id != expected_vote_id:
         _expected = f"line {position - 1}'s vote_id to be {expected_vote_id} (mint order, no gaps, no dups)"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: vote_id got {vote_id!r}",
             next_action=_repair_path(run_file),
         )
     if vote_run_id != manifest_run_id:
         _expected = f"every vote line's run_id to match the manifest's ({manifest_run_id!r})"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: run_id got {vote_run_id!r}",
             next_action=_repair_path(run_file),
         )
     return (vote_id, pair, winner, comparator_id, comparator_class, notes, supersedes, presentation_order)
 
 
 class Persist:
     """Persist — the run's file-backed container: the door composed, the bytes appended.
 
     Purpose: Persist the run state across CLI invocations — ONE JSONL file per
     run (the manifest line FIRST, then one vote line per cast in mint order),
     the door composed ONLY (fresh Registry() + Session(registry) at the
     factories; the reads delegate through the door — the manifest read the
     one held-record exception (register_run's own mint, re-minted at load's
     reconstruction); no core store attribute ever touched — the fence held
     by construction); SAVE-AT-CAST: the capture
     point at cast_vote's OWN return, one write of one complete line + newline,
     flush (the crash window bounded to one cast, named); acknowledged=True
     appends NOTHING (the dedup IS the idempotence); the failed append refuses
     loudly; single-writer BY CONTRACT; the round-trip property over the
     FIELD-SELECTED CLOCK-FREE surface (the stamps named and excluded by
     construction — registered_at, recorded_at re-mint at the re-register and
     the re-casts); the corrupt file refused whole (the pre-pass before the
     first re-cast); the two id spaces named, never conflated (the in-file
     run_id the door's verbatim handle; the file's stem the cross-process
     identity).
     Refuses when: StoreRefusedError — the store's OWN refusal (the missing
         file at load, the corrupt file's trigger set, the failed append); the
         door's refusals (VotesRefusedError, TallyRefusedError) and ExhaustedQueue
         ride through VERBATIM, BY TYPE, never wrapped (the lineage kept honest).
     Re-run: the reads are the door's (pure over its stores); cast is
         append-only at both tiers; load reconstructs identically over the
         clock-free surface (the round-trip property, run-store-brief §3).
     Touches: only its own run file (append-only; the manifest line written
         once at register) — no core store, no subprocess, no DB; the core stays
         untouched.
     Provenance: Q-cli-persistence (FILE-BACKED, the seam's ruling),
         G-RUN-STORE (the four conditions), run-store-brief §1-§4 (the container,
         the mechanics, the round-trip, the refusals), the naming law ("Persist
         the run state across CLI invocations" — the act's first word).
     """
 
     def __init__(self, session: Session, handle: str, run_file: Path, manifest: RunManifest) -> None:
         """Initialize the container over the injected parts.
 
         Purpose: hold the door's session, the run's in-file handle (the door's
         verbatim run_id), the run file's path, and the run's frozen ground (the
         RunManifest register_run mints — captured whole at BOTH factories:
         register's own mint, load's reconstruction — the parts injected; the
         factories compose (store-as-parameter; never a module-level
         singleton — test isolation).
         Refuses when: never.
         Re-run: idempotent — a fresh container over the given parts.
         Touches: only its own references.
         Provenance: run-store-brief §1 (the container's constructor, the
         parts-injected ruling), the ux build's sixth query (the manifest held
         from construction), G-RUN-STORE.
         """
         self._session = session
         self._handle = handle
         self._run_file = run_file
         self._manifest = manifest
 
     @classmethod
     def register(
         cls,
         store_home: Path,
         items: Sequence[Sequence[str] | ItemRow],
         operator: OperatorDeclaration,
         quorum: int = 1,
-        ask_policy: Mapping[str, object] | None = None,
+        ask_policy: dict[str, int | str] | None = None,
     ) -> Persist:
         """Register the run at the door and write its manifest line.
 
         Purpose: compose the door fresh (Registry() + Session(registry)),
         register_run (the door's refusals riding through verbatim — raised
         before any byte lands), mint the FILE name per the store-home scan
         (max RUN-{n} + 1 — the store's own mint, continuing post-load: the
         dir is the truth), and write the manifest line ONCE (one write of one
         complete line + newline, flush) — the door's own run_id riding the
         line verbatim (the accepted oddity named: file RUN-0007.jsonl's lines
         may say RUN-0001 — the equality surface is door-side, translation
         buys no stability).
         Refuses when: the door refuses registration (VotesRefusedError,
         verbatim — before any byte lands); the append refuses loudly
         (StoreRefusedError, the OS error verbatim).
         Re-run: deterministic given the store home's state; the file-name
         mint continues the home's max (the dir is the truth).
         Touches: the store home (created if absent) and the new run file —
         nothing of the core's.
         Provenance: run-store-brief §1 (the register factory), §2 (the
         file-name mint, the manifest line written ONCE), §3 (the two id
         spaces), Q-cli-persistence, G-RUN-STORE condition 2.
         """
         session = Session(Registry())
         run_id, manifest, _count = session.register_run(items, operator, quorum)
         store_home.mkdir(parents=True, exist_ok=True)
         run_file = store_home / f"{_RUN_FILE_PREFIX}{cls._scan_next_run_number(store_home):04d}{_RUN_FILE_SUFFIX}"
         persist = cls(session, run_id, run_file, manifest)
-        manifest_line = {
+        manifest_line: dict[str, str | list[list[str]] | Mapping[str, object] | int] = {
             "kind": _KIND_MANIFEST,
             "run_id": manifest.run_id,
             "items": [[row.id, row.label] for row in manifest.items],
             "operator": {
                 "id": manifest.operator.id,
                 "question": manifest.operator.question,
                 "verdicts": sorted(manifest.operator.verdicts),
             },
             "quorum": manifest.quorum,
             "registered_at": manifest.registered_at,
         }
         if ask_policy is not None:
             manifest_line["ask_policy"] = ask_policy
         persist._append_line(
             manifest_line,
             expected="the manifest line durable on disk at register_run's return (the single write, once)",
```
## Reported by togo — 2026-11-30T15:55:57Z

PIECE 11 rev 2: the hunk header's counts corrected — 361 → 362

```diff
--- a/src/prioritree/run_store.py
+++ b/src/prioritree/run_store.py
@@ -328,362 +328,362 @@
     line: Mapping[str, object],
     position: int,
     run_file: Path,
-) -> Mapping[str, object] | None:
+) -> dict[str, int | str] | None:
     """Read the manifest's ask_policy — the absent field None, the present field grammar-checked.
 
     Purpose: the seventh key's honest read — the ABSENT field returns None
     (the legacy six-key line's own form: the downstream legacy full-schedule
     behavior, the additive law — every pre-key run file loads byte-identically);
     the PRESENT field must carry its grammar whole (kind exactly
     "binary-insertion-spine", s an int >= 1, seed an int — the _require_*
     discipline's own field helpers reused), a malformed policy refusing
     ThreePart-shaped naming the line (StoreRefusedError, the load refuses
     the corrupt file whole).
     Refuses when: the field is present but malformed — not an object, a
     missing or mistyped member, the wrong kind, or s below 1.
     Re-run: deterministic — the same line raises the same refusal or returns
     the same policy.
     Touches: nothing — a pure validation over its arguments.
     Provenance: pilot.md §2 (the seventh key's exact shape + the loader's
     back-compat), run-store-brief §4 triggers 3-4 (the form-check school).
     """
     if "ask_policy" not in line:
         return None
     value = line["ask_policy"]
     if not isinstance(value, dict):
         _expected = "the 'ask_policy' field a flat JSON object (kind, s, seed)"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     policy_object = cast("dict[str, object]", value)
     kind_value = _require_str_field(policy_object, "kind", position, run_file)
     if kind_value != "binary-insertion-spine":
         _expected = "kind exactly 'binary-insertion-spine'"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: kind got {kind_value!r}",
             next_action=_repair_path(run_file),
         )
     s_value = _require_int_field(policy_object, "s", position, run_file)
     if s_value < 1:
         _expected = "s an int >= 1"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: s got {s_value!r}",
             next_action=_repair_path(run_file),
         )
-    _seed_value = _require_int_field(policy_object, "seed", position, run_file)
-    return value
+    seed_value = _require_int_field(policy_object, "seed", position, run_file)
+    return {"kind": kind_value, "s": s_value, "seed": seed_value}
 
 
 def _require_items_field(line: Mapping[str, object], position: int, run_file: Path) -> list[tuple[str, str]]:
     """Return the manifest's items as (id, label) pairs, payload order preserved.
 
     Purpose: enforce the items' wire form — a JSON array of [id, label]
     arrays, the payload order the round-trip's equality surface asserts.
     Refuses when: the field is missing, not an array, or a member is not a
     2-length array of strings (triggers 3-4).
     Re-run: deterministic.
     Touches: nothing.
     Provenance: run-store-brief §2 (items [[id, label], ...] — payload order
     preserved), §4 triggers 3-4.
     """
     if "items" not in line:
         _expected = "an 'items' field on the manifest line"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: the field is missing",
             next_action=_repair_path(run_file),
         )
     value = line["items"]
     if not isinstance(value, list):
         _expected = "the 'items' field a JSON array of [id, label] arrays"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     rows: list[tuple[str, str]] = []
     raw_rows = cast("list[object]", value)
     for slot, row in enumerate(raw_rows):
         if (
             not isinstance(row, list)
             or len(cast("list[object]", row)) != _PAIR_LENGTH
             or not isinstance(cast("list[object]", row)[0], str)
             or not isinstance(cast("list[object]", row)[1], str)
         ):
             _expected = f"items[{slot}] a 2-length JSON array of strings"
             raise StoreRefusedError(
                 expected=_expected,
                 found=f"line {position}: {row!r}",
                 next_action=_repair_path(run_file),
             )
         members = cast("list[str]", row)
         rows.append((members[0], members[1]))
     return rows
 
 
 def _require_verdicts_field(line: Mapping[str, object], position: int, run_file: Path) -> list[str]:
     """Return the operator's declared verdicts as the sorted-wire array.
 
     Purpose: enforce the verdicts' wire form — a JSON array of strings (the
     frozenset serialized SORTED for deterministic bytes, restored type-exact
     as a frozenset at the re-register; the store never constructs the frozen
     value itself — the door re-derives it).
     Refuses when: the field is missing, not an array, or a member is not a
     string (triggers 3-4).
     Re-run: deterministic.
     Touches: nothing.
     Provenance: run-store-brief §2 (the frozenset as a SORTED array on the
     wire), §4 triggers 3-4.
     """
     if "verdicts" not in line:
         _expected = "a 'verdicts' field on the operator object"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: the field is missing",
             next_action=_repair_path(run_file),
         )
     value = line["verdicts"]
     if not isinstance(value, list) or any(not isinstance(member, str) for member in cast("list[object]", value)):
         _expected = "the 'verdicts' field a JSON array of strings"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     return cast("list[str]", value)
 
 
 def _require_operator_field(line: Mapping[str, object], position: int, run_file: Path) -> dict[str, object]:
     """Return the manifest's operator object, refusing the missing or mistyped.
 
     Purpose: enforce the operator's wire form — a flat JSON object (its id,
     question, verdicts validated by their own field helpers).
     Refuses when: the field is missing or not an object (triggers 3-4).
     Re-run: deterministic.
     Touches: nothing.
     Provenance: run-store-brief §2 (operator: id, question, verdicts), §4
     triggers 3-4.
     """
     if "operator" not in line:
         _expected = "an 'operator' field on the manifest line"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: the field is missing",
             next_action=_repair_path(run_file),
         )
     value = line["operator"]
     if not isinstance(value, dict):
         _expected = "the 'operator' field a flat JSON object (id, question, verdicts)"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     return cast("dict[str, object]", value)
 
 
 def _validate_vote_line(
     line: Mapping[str, object],
     position: int,
     ground: tuple[str, frozenset[str], set[str], Mapping[str, tuple[str, str]]],
     run_file: Path,
 ) -> tuple[str, tuple[str, str], str, str, str, str | None, str | None, str]:
     """Validate one vote line against the manifest's ground, refusing the corrupt.
 
     Purpose: the pre-pass's per-line core — extract the ten grammar fields
     (the seven cast fields + the two stamps carried as data + the
     presentation_order token — the absent field the honest canonical
     default), then the six
     value triggers: the winner from the manifest's declared verdicts, the
     comparator_class from the ruled class set, the pair's ids from the
     manifest's items, the supersedes resolving to an EARLIER line's pair,
     the vote_id in mint order (VOTE-{i+1:04d} — gaps, dups, disorder all
     refused: a shifted re-mint would orphan every correction), and the
     run_id matching the manifest's; every refusal in the three-field
     grammar naming the line; the accumulated earlier_pairs consulted for
     the supersedes ground truth (an earlier line's pair, same run).
     Refuses when: any field missing or mistyped (the field helpers' own
         refusals); any value trigger violated — each raising StoreRefusedError
         before any byte rebuilds (the pre-pass's own law: the re-casts cannot
         refuse mid-rebuild).
     Re-run: deterministic — the same line against the same ground raises
         the same verdict.
     Touches: nothing — a pure validation over its arguments.
     Provenance: run-store-brief §4 (the trigger set, the pre-pass), the
         C901 extraction precedent (tally's _dominance_adjacency — the load
         restructure cure).
     """
     manifest_run_id, declared_verdicts_set, item_id_set, earlier_pairs = ground
     vote_id = _require_str_field(line, "vote_id", position, run_file)
     vote_run_id = _require_str_field(line, "run_id", position, run_file)
     pair = _require_pair_field(line, "pair", position, run_file)
     winner = _require_str_field(line, "winner", position, run_file)
     comparator_id = _require_str_field(line, "comparator_id", position, run_file)
     comparator_class = _require_str_field(line, "comparator_class", position, run_file)
     _recorded_at = _require_str_field(line, "recorded_at", position, run_file)
     notes = _require_optional_str_field(line, "notes", position, run_file)
     supersedes = _require_optional_str_field(line, "supersedes", position, run_file)
     presentation_order = _read_presentation_order_field(line, position, run_file)
     if winner not in declared_verdicts_set:
         _expected = f"a winner from the manifest's declared verdicts {sorted(declared_verdicts_set)}"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: winner got {winner!r}",
             next_action=_repair_path(run_file),
         )
     if comparator_class not in COMPARATOR_CLASSES:
         _expected = f"a comparator_class from {sorted(COMPARATOR_CLASSES)}"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: comparator_class got {comparator_class!r}",
             next_action=_repair_path(run_file),
         )
     if pair[0] not in item_id_set or pair[1] not in item_id_set:
         _expected = f"a pair of ids from the manifest's {len(item_id_set)} items"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: pair got {list(pair)!r}",
             next_action=_repair_path(run_file),
         )
     if supersedes is not None:
         target_pair = earlier_pairs.get(supersedes)
         if target_pair is None or target_pair != pair:
             _expected = "a supersedes resolving to an EARLIER vote line, same run, same pair"
             raise StoreRefusedError(
                 expected=_expected,
                 found=f"line {position}: supersedes got {supersedes!r}",
                 next_action=_repair_path(run_file),
             )
     expected_vote_id = f"{VOTE_PREFIX}{position - 1:04d}"
     if vote_id != expected_vote_id:
         _expected = f"line {position - 1}'s vote_id to be {expected_vote_id} (mint order, no gaps, no dups)"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: vote_id got {vote_id!r}",
             next_action=_repair_path(run_file),
         )
     if vote_run_id != manifest_run_id:
         _expected = f"every vote line's run_id to match the manifest's ({manifest_run_id!r})"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: run_id got {vote_run_id!r}",
             next_action=_repair_path(run_file),
         )
     return (vote_id, pair, winner, comparator_id, comparator_class, notes, supersedes, presentation_order)
 
 
 class Persist:
     """Persist — the run's file-backed container: the door composed, the bytes appended.
 
     Purpose: Persist the run state across CLI invocations — ONE JSONL file per
     run (the manifest line FIRST, then one vote line per cast in mint order),
     the door composed ONLY (fresh Registry() + Session(registry) at the
     factories; the reads delegate through the door — the manifest read the
     one held-record exception (register_run's own mint, re-minted at load's
     reconstruction); no core store attribute ever touched — the fence held
     by construction); SAVE-AT-CAST: the capture
     point at cast_vote's OWN return, one write of one complete line + newline,
     flush (the crash window bounded to one cast, named); acknowledged=True
     appends NOTHING (the dedup IS the idempotence); the failed append refuses
     loudly; single-writer BY CONTRACT; the round-trip property over the
     FIELD-SELECTED CLOCK-FREE surface (the stamps named and excluded by
     construction — registered_at, recorded_at re-mint at the re-register and
     the re-casts); the corrupt file refused whole (the pre-pass before the
     first re-cast); the two id spaces named, never conflated (the in-file
     run_id the door's verbatim handle; the file's stem the cross-process
     identity).
     Refuses when: StoreRefusedError — the store's OWN refusal (the missing
         file at load, the corrupt file's trigger set, the failed append); the
         door's refusals (VotesRefusedError, TallyRefusedError) and ExhaustedQueue
         ride through VERBATIM, BY TYPE, never wrapped (the lineage kept honest).
     Re-run: the reads are the door's (pure over its stores); cast is
         append-only at both tiers; load reconstructs identically over the
         clock-free surface (the round-trip property, run-store-brief §3).
     Touches: only its own run file (append-only; the manifest line written
         once at register) — no core store, no subprocess, no DB; the core stays
         untouched.
     Provenance: Q-cli-persistence (FILE-BACKED, the seam's ruling),
         G-RUN-STORE (the four conditions), run-store-brief §1-§4 (the container,
         the mechanics, the round-trip, the refusals), the naming law ("Persist
         the run state across CLI invocations" — the act's first word).
     """
 
     def __init__(self, session: Session, handle: str, run_file: Path, manifest: RunManifest) -> None:
         """Initialize the container over the injected parts.
 
         Purpose: hold the door's session, the run's in-file handle (the door's
         verbatim run_id), the run file's path, and the run's frozen ground (the
         RunManifest register_run mints — captured whole at BOTH factories:
         register's own mint, load's reconstruction — the parts injected; the
         factories compose (store-as-parameter; never a module-level
         singleton — test isolation).
         Refuses when: never.
         Re-run: idempotent — a fresh container over the given parts.
         Touches: only its own references.
         Provenance: run-store-brief §1 (the container's constructor, the
         parts-injected ruling), the ux build's sixth query (the manifest held
         from construction), G-RUN-STORE.
         """
         self._session = session
         self._handle = handle
         self._run_file = run_file
         self._manifest = manifest
 
     @classmethod
     def register(
         cls,
         store_home: Path,
         items: Sequence[Sequence[str] | ItemRow],
         operator: OperatorDeclaration,
         quorum: int = 1,
-        ask_policy: Mapping[str, object] | None = None,
+        ask_policy: dict[str, int | str] | None = None,
     ) -> Persist:
         """Register the run at the door and write its manifest line.
 
         Purpose: compose the door fresh (Registry() + Session(registry)),
         register_run (the door's refusals riding through verbatim — raised
         before any byte lands), mint the FILE name per the store-home scan
         (max RUN-{n} + 1 — the store's own mint, continuing post-load: the
         dir is the truth), and write the manifest line ONCE (one write of one
         complete line + newline, flush) — the door's own run_id riding the
         line verbatim (the accepted oddity named: file RUN-0007.jsonl's lines
         may say RUN-0001 — the equality surface is door-side, translation
         buys no stability).
         Refuses when: the door refuses registration (VotesRefusedError,
         verbatim — before any byte lands); the append refuses loudly
         (StoreRefusedError, the OS error verbatim).
         Re-run: deterministic given the store home's state; the file-name
         mint continues the home's max (the dir is the truth).
         Touches: the store home (created if absent) and the new run file —
         nothing of the core's.
         Provenance: run-store-brief §1 (the register factory), §2 (the
         file-name mint, the manifest line written ONCE), §3 (the two id
         spaces), Q-cli-persistence, G-RUN-STORE condition 2.
         """
         session = Session(Registry())
         run_id, manifest, _count = session.register_run(items, operator, quorum)
         store_home.mkdir(parents=True, exist_ok=True)
         run_file = store_home / f"{_RUN_FILE_PREFIX}{cls._scan_next_run_number(store_home):04d}{_RUN_FILE_SUFFIX}"
         persist = cls(session, run_id, run_file, manifest)
-        manifest_line = {
+        manifest_line: dict[str, str | list[list[str]] | Mapping[str, object] | int] = {
             "kind": _KIND_MANIFEST,
             "run_id": manifest.run_id,
             "items": [[row.id, row.label] for row in manifest.items],
             "operator": {
                 "id": manifest.operator.id,
                 "question": manifest.operator.question,
                 "verdicts": sorted(manifest.operator.verdicts),
             },
             "quorum": manifest.quorum,
             "registered_at": manifest.registered_at,
         }
         if ask_policy is not None:
             manifest_line["ask_policy"] = ask_policy
         persist._append_line(
             manifest_line,
             expected="the manifest line durable on disk at register_run's return (the single write, once)",
```
## Reported by togo — 2026-11-30T16:30:39Z

PIECE 11 rev 3: the header corrected — 362 → 361, the recount confirmed

```diff
--- a/src/prioritree/run_store.py
+++ b/src/prioritree/run_store.py
@@ -328,361 +328,361 @@
     line: Mapping[str, object],
     position: int,
     run_file: Path,
-) -> Mapping[str, object] | None:
+) -> dict[str, int | str] | None:
     """Read the manifest's ask_policy — the absent field None, the present field grammar-checked.
 
     Purpose: the seventh key's honest read — the ABSENT field returns None
     (the legacy six-key line's own form: the downstream legacy full-schedule
     behavior, the additive law — every pre-key run file loads byte-identically);
     the PRESENT field must carry its grammar whole (kind exactly
     "binary-insertion-spine", s an int >= 1, seed an int — the _require_*
     discipline's own field helpers reused), a malformed policy refusing
     ThreePart-shaped naming the line (StoreRefusedError, the load refuses
     the corrupt file whole).
     Refuses when: the field is present but malformed — not an object, a
     missing or mistyped member, the wrong kind, or s below 1.
     Re-run: deterministic — the same line raises the same refusal or returns
     the same policy.
     Touches: nothing — a pure validation over its arguments.
     Provenance: pilot.md §2 (the seventh key's exact shape + the loader's
     back-compat), run-store-brief §4 triggers 3-4 (the form-check school).
     """
     if "ask_policy" not in line:
         return None
     value = line["ask_policy"]
     if not isinstance(value, dict):
         _expected = "the 'ask_policy' field a flat JSON object (kind, s, seed)"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     policy_object = cast("dict[str, object]", value)
     kind_value = _require_str_field(policy_object, "kind", position, run_file)
     if kind_value != "binary-insertion-spine":
         _expected = "kind exactly 'binary-insertion-spine'"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: kind got {kind_value!r}",
             next_action=_repair_path(run_file),
         )
     s_value = _require_int_field(policy_object, "s", position, run_file)
     if s_value < 1:
         _expected = "s an int >= 1"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: s got {s_value!r}",
             next_action=_repair_path(run_file),
         )
-    _seed_value = _require_int_field(policy_object, "seed", position, run_file)
-    return value
+    seed_value = _require_int_field(policy_object, "seed", position, run_file)
+    return {"kind": kind_value, "s": s_value, "seed": seed_value}
 
 
 def _require_items_field(line: Mapping[str, object], position: int, run_file: Path) -> list[tuple[str, str]]:
     """Return the manifest's items as (id, label) pairs, payload order preserved.
 
     Purpose: enforce the items' wire form — a JSON array of [id, label]
     arrays, the payload order the round-trip's equality surface asserts.
     Refuses when: the field is missing, not an array, or a member is not a
     2-length array of strings (triggers 3-4).
     Re-run: deterministic.
     Touches: nothing.
     Provenance: run-store-brief §2 (items [[id, label], ...] — payload order
     preserved), §4 triggers 3-4.
     """
     if "items" not in line:
         _expected = "an 'items' field on the manifest line"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: the field is missing",
             next_action=_repair_path(run_file),
         )
     value = line["items"]
     if not isinstance(value, list):
         _expected = "the 'items' field a JSON array of [id, label] arrays"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     rows: list[tuple[str, str]] = []
     raw_rows = cast("list[object]", value)
     for slot, row in enumerate(raw_rows):
         if (
             not isinstance(row, list)
             or len(cast("list[object]", row)) != _PAIR_LENGTH
             or not isinstance(cast("list[object]", row)[0], str)
             or not isinstance(cast("list[object]", row)[1], str)
         ):
             _expected = f"items[{slot}] a 2-length JSON array of strings"
             raise StoreRefusedError(
                 expected=_expected,
                 found=f"line {position}: {row!r}",
                 next_action=_repair_path(run_file),
             )
         members = cast("list[str]", row)
         rows.append((members[0], members[1]))
     return rows
 
 
 def _require_verdicts_field(line: Mapping[str, object], position: int, run_file: Path) -> list[str]:
     """Return the operator's declared verdicts as the sorted-wire array.
 
     Purpose: enforce the verdicts' wire form — a JSON array of strings (the
     frozenset serialized SORTED for deterministic bytes, restored type-exact
     as a frozenset at the re-register; the store never constructs the frozen
     value itself — the door re-derives it).
     Refuses when: the field is missing, not an array, or a member is not a
     string (triggers 3-4).
     Re-run: deterministic.
     Touches: nothing.
     Provenance: run-store-brief §2 (the frozenset as a SORTED array on the
     wire), §4 triggers 3-4.
     """
     if "verdicts" not in line:
         _expected = "a 'verdicts' field on the operator object"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: the field is missing",
             next_action=_repair_path(run_file),
         )
     value = line["verdicts"]
     if not isinstance(value, list) or any(not isinstance(member, str) for member in cast("list[object]", value)):
         _expected = "the 'verdicts' field a JSON array of strings"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     return cast("list[str]", value)
 
 
 def _require_operator_field(line: Mapping[str, object], position: int, run_file: Path) -> dict[str, object]:
     """Return the manifest's operator object, refusing the missing or mistyped.
 
     Purpose: enforce the operator's wire form — a flat JSON object (its id,
     question, verdicts validated by their own field helpers).
     Refuses when: the field is missing or not an object (triggers 3-4).
     Re-run: deterministic.
     Touches: nothing.
     Provenance: run-store-brief §2 (operator: id, question, verdicts), §4
     triggers 3-4.
     """
     if "operator" not in line:
         _expected = "an 'operator' field on the manifest line"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: the field is missing",
             next_action=_repair_path(run_file),
         )
     value = line["operator"]
     if not isinstance(value, dict):
         _expected = "the 'operator' field a flat JSON object (id, question, verdicts)"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: {value!r}",
             next_action=_repair_path(run_file),
         )
     return cast("dict[str, object]", value)
 
 
 def _validate_vote_line(
     line: Mapping[str, object],
     position: int,
     ground: tuple[str, frozenset[str], set[str], Mapping[str, tuple[str, str]]],
     run_file: Path,
 ) -> tuple[str, tuple[str, str], str, str, str, str | None, str | None, str]:
     """Validate one vote line against the manifest's ground, refusing the corrupt.
 
     Purpose: the pre-pass's per-line core — extract the ten grammar fields
     (the seven cast fields + the two stamps carried as data + the
     presentation_order token — the absent field the honest canonical
     default), then the six
     value triggers: the winner from the manifest's declared verdicts, the
     comparator_class from the ruled class set, the pair's ids from the
     manifest's items, the supersedes resolving to an EARLIER line's pair,
     the vote_id in mint order (VOTE-{i+1:04d} — gaps, dups, disorder all
     refused: a shifted re-mint would orphan every correction), and the
     run_id matching the manifest's; every refusal in the three-field
     grammar naming the line; the accumulated earlier_pairs consulted for
     the supersedes ground truth (an earlier line's pair, same run).
     Refuses when: any field missing or mistyped (the field helpers' own
         refusals); any value trigger violated — each raising StoreRefusedError
         before any byte rebuilds (the pre-pass's own law: the re-casts cannot
         refuse mid-rebuild).
     Re-run: deterministic — the same line against the same ground raises
         the same verdict.
     Touches: nothing — a pure validation over its arguments.
     Provenance: run-store-brief §4 (the trigger set, the pre-pass), the
         C901 extraction precedent (tally's _dominance_adjacency — the load
         restructure cure).
     """
     manifest_run_id, declared_verdicts_set, item_id_set, earlier_pairs = ground
     vote_id = _require_str_field(line, "vote_id", position, run_file)
     vote_run_id = _require_str_field(line, "run_id", position, run_file)
     pair = _require_pair_field(line, "pair", position, run_file)
     winner = _require_str_field(line, "winner", position, run_file)
     comparator_id = _require_str_field(line, "comparator_id", position, run_file)
     comparator_class = _require_str_field(line, "comparator_class", position, run_file)
     _recorded_at = _require_str_field(line, "recorded_at", position, run_file)
     notes = _require_optional_str_field(line, "notes", position, run_file)
     supersedes = _require_optional_str_field(line, "supersedes", position, run_file)
     presentation_order = _read_presentation_order_field(line, position, run_file)
     if winner not in declared_verdicts_set:
         _expected = f"a winner from the manifest's declared verdicts {sorted(declared_verdicts_set)}"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: winner got {winner!r}",
             next_action=_repair_path(run_file),
         )
     if comparator_class not in COMPARATOR_CLASSES:
         _expected = f"a comparator_class from {sorted(COMPARATOR_CLASSES)}"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: comparator_class got {comparator_class!r}",
             next_action=_repair_path(run_file),
         )
     if pair[0] not in item_id_set or pair[1] not in item_id_set:
         _expected = f"a pair of ids from the manifest's {len(item_id_set)} items"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: pair got {list(pair)!r}",
             next_action=_repair_path(run_file),
         )
     if supersedes is not None:
         target_pair = earlier_pairs.get(supersedes)
         if target_pair is None or target_pair != pair:
             _expected = "a supersedes resolving to an EARLIER vote line, same run, same pair"
             raise StoreRefusedError(
                 expected=_expected,
                 found=f"line {position}: supersedes got {supersedes!r}",
                 next_action=_repair_path(run_file),
             )
     expected_vote_id = f"{VOTE_PREFIX}{position - 1:04d}"
     if vote_id != expected_vote_id:
         _expected = f"line {position - 1}'s vote_id to be {expected_vote_id} (mint order, no gaps, no dups)"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: vote_id got {vote_id!r}",
             next_action=_repair_path(run_file),
         )
     if vote_run_id != manifest_run_id:
         _expected = f"every vote line's run_id to match the manifest's ({manifest_run_id!r})"
         raise StoreRefusedError(
             expected=_expected,
             found=f"line {position}: run_id got {vote_run_id!r}",
             next_action=_repair_path(run_file),
         )
     return (vote_id, pair, winner, comparator_id, comparator_class, notes, supersedes, presentation_order)
 
 
 class Persist:
     """Persist — the run's file-backed container: the door composed, the bytes appended.
 
     Purpose: Persist the run state across CLI invocations — ONE JSONL file per
     run (the manifest line FIRST, then one vote line per cast in mint order),
     the door composed ONLY (fresh Registry() + Session(registry) at the
     factories; the reads delegate through the door — the manifest read the
     one held-record exception (register_run's own mint, re-minted at load's
     reconstruction); no core store attribute ever touched — the fence held
     by construction); SAVE-AT-CAST: the capture
     point at cast_vote's OWN return, one write of one complete line + newline,
     flush (the crash window bounded to one cast, named); acknowledged=True
     appends NOTHING (the dedup IS the idempotence); the failed append refuses
     loudly; single-writer BY CONTRACT; the round-trip property over the
     FIELD-SELECTED CLOCK-FREE surface (the stamps named and excluded by
     construction — registered_at, recorded_at re-mint at the re-register and
     the re-casts); the corrupt file refused whole (the pre-pass before the
     first re-cast); the two id spaces named, never conflated (the in-file
     run_id the door's verbatim handle; the file's stem the cross-process
     identity).
     Refuses when: StoreRefusedError — the store's OWN refusal (the missing
         file at load, the corrupt file's trigger set, the failed append); the
         door's refusals (VotesRefusedError, TallyRefusedError) and ExhaustedQueue
         ride through VERBATIM, BY TYPE, never wrapped (the lineage kept honest).
     Re-run: the reads are the door's (pure over its stores); cast is
         append-only at both tiers; load reconstructs identically over the
         clock-free surface (the round-trip property, run-store-brief §3).
     Touches: only its own run file (append-only; the manifest line written
         once at register) — no core store, no subprocess, no DB; the core stays
         untouched.
     Provenance: Q-cli-persistence (FILE-BACKED, the seam's ruling),
         G-RUN-STORE (the four conditions), run-store-brief §1-§4 (the container,
         the mechanics, the round-trip, the refusals), the naming law ("Persist
         the run state across CLI invocations" — the act's first word).
     """
 
     def __init__(self, session: Session, handle: str, run_file: Path, manifest: RunManifest) -> None:
         """Initialize the container over the injected parts.
 
         Purpose: hold the door's session, the run's in-file handle (the door's
         verbatim run_id), the run file's path, and the run's frozen ground (the
         RunManifest register_run mints — captured whole at BOTH factories:
         register's own mint, load's reconstruction — the parts injected; the
         factories compose (store-as-parameter; never a module-level
         singleton — test isolation).
         Refuses when: never.
         Re-run: idempotent — a fresh container over the given parts.
         Touches: only its own references.
         Provenance: run-store-brief §1 (the container's constructor, the
         parts-injected ruling), the ux build's sixth query (the manifest held
         from construction), G-RUN-STORE.
         """
         self._session = session
         self._handle = handle
         self._run_file = run_file
         self._manifest = manifest
 
     @classmethod
     def register(
         cls,
         store_home: Path,
         items: Sequence[Sequence[str] | ItemRow],
         operator: OperatorDeclaration,
         quorum: int = 1,
-        ask_policy: Mapping[str, object] | None = None,
+        ask_policy: dict[str, int | str] | None = None,
     ) -> Persist:
         """Register the run at the door and write its manifest line.
 
         Purpose: compose the door fresh (Registry() + Session(registry)),
         register_run (the door's refusals riding through verbatim — raised
         before any byte lands), mint the FILE name per the store-home scan
         (max RUN-{n} + 1 — the store's own mint, continuing post-load: the
         dir is the truth), and write the manifest line ONCE (one write of one
         complete line + newline, flush) — the door's own run_id riding the
         line verbatim (the accepted oddity named: file RUN-0007.jsonl's lines
         may say RUN-0001 — the equality surface is door-side, translation
         buys no stability).
         Refuses when: the door refuses registration (VotesRefusedError,
         verbatim — before any byte lands); the append refuses loudly
         (StoreRefusedError, the OS error verbatim).
         Re-run: deterministic given the store home's state; the file-name
         mint continues the home's max (the dir is the truth).
         Touches: the store home (created if absent) and the new run file —
         nothing of the core's.
         Provenance: run-store-brief §1 (the register factory), §2 (the
         file-name mint, the manifest line written ONCE), §3 (the two id
         spaces), Q-cli-persistence, G-RUN-STORE condition 2.
         """
         session = Session(Registry())
         run_id, manifest, _count = session.register_run(items, operator, quorum)
         store_home.mkdir(parents=True, exist_ok=True)
         run_file = store_home / f"{_RUN_FILE_PREFIX}{cls._scan_next_run_number(store_home):04d}{_RUN_FILE_SUFFIX}"
         persist = cls(session, run_id, run_file, manifest)
-        manifest_line = {
+        manifest_line: dict[str, str | list[list[str]] | Mapping[str, object] | int] = {
             "kind": _KIND_MANIFEST,
             "run_id": manifest.run_id,
             "items": [[row.id, row.label] for row in manifest.items],
             "operator": {
                 "id": manifest.operator.id,
                 "question": manifest.operator.question,
                 "verdicts": sorted(manifest.operator.verdicts),
             },
             "quorum": manifest.quorum,
             "registered_at": manifest.registered_at,
         }
         if ask_policy is not None:
             manifest_line["ask_policy"] = ask_policy
         persist._append_line(
             manifest_line,
             expected="the manifest line durable on disk at register_run's return (the single write, once)",
```
## Reported by togo — 2026-11-30T16:47:33Z

PIECE 11 rev 4: the two type findings as two minimal hunks

```diff
--- a/src/prioritree/run_store.py
+++ b/src/prioritree/run_store.py
@@ -328,4 +328,4 @@
     line: Mapping[str, object],
     position: int,
     run_file: Path,
-) -> Mapping[str, object] | None:
+) -> dict[str, int | str] | None:
     """Read the manifest's ask_policy — the absent field None, the present field grammar-checked.
@@ -669,4 +669,4 @@
         store_home.mkdir(parents=True, exist_ok=True)
         run_file = store_home / f"{_RUN_FILE_PREFIX}{cls._scan_next_run_number(store_home):04d}{_RUN_FILE_SUFFIX}"
         persist = cls(session, run_id, run_file, manifest)
-        manifest_line = {
+        manifest_line: dict[str, object] = {
             "kind": _KIND_MANIFEST,
             "run_id": manifest.run_id,
```
## Reported by togo — 2026-11-30T17:03:49Z

PIECE 12 [LEG 2]: session's serve walk — the policy branch + the DONE's WITH form

```diff
--- a/src/prioritree/session.py
+++ b/src/prioritree/session.py
@@ -33,3 +33,4 @@
 if TYPE_CHECKING:
     from collections.abc import Sequence
 
+from prioritree.derivation import AskPolicy, derive
 from prioritree.policy import missing_classes
@@ -275,6 +275,59 @@
         queue = schedule_pairs([row.id for row in manifest.items], seed=resolved)
         census = self._ledger.read_vote_state(run_id)
         corroborations = _counted_class_counts(manifest.run_id, census.vote_log)
+        # The policy branch — the manifest's ask_policy present: the derivation's
+        # ask-order drives the walk (the spine's order, the census-aware pick
+        # preserved — the first pair in ask_order + re_asks under quorum or
+        # uncorroborated); absent: the legacy full-queue walk below,
+        # byte-identical (the additive law, pilot.md §3).
+        ask_policy = getattr(manifest, "ask_policy", None)
+        if ask_policy is not None:
+            manifest_order = tuple(row.id for row in manifest.items)
+            policy = AskPolicy(
+                kind=ask_policy["kind"],
+                s=ask_policy["s"],
+                seed=ask_policy["seed"],
+                manifest_order=manifest_order,
+            )
+            derived = derive(
+                frozenset(manifest_order),
+                ask_policy["seed"],
+                policy,
+                [
+                    {
+                        "vote_id": record.vote_id,
+                        "run_id": record.run_id,
+                        "pair": (record.pair.item_a, record.pair.item_b),
+                        "winner": record.winner,
+                        "comparator_id": record.comparator_id,
+                        "comparator_class": record.comparator_class,
+                        "supersedes": record.supersedes,
+                    }
+                    for record in census.vote_log
+                ],
+            )
+            for pair in derived.ask_order + derived.re_asks:
+                canon = Pair(pair[0], pair[1])
+                count = census.per_pair_counts[canon]
+                if count < manifest.quorum or missing_classes(corroborations.get(canon, {})):
+                    return (pair[0], pair[1], count)
+            counted = sum(1 for kind in derived.license_classes.values() if kind != "closure-licensed")
+            raise ExhaustedQueue(
+                expected=(
+                    f"all {counted} counted pairs (the spine's asked pairs WITH the verify-samples) at quorum "
+                    f"k={manifest.quorum} AND corroborated (>=1 human AND >=1 llm per pair); the licensed "
+                    "skips waived at the floor's per-pair law, audited at the s-sample"
+                ),
+                found=(
+                    "the queue is exhausted — the walk fell through with no under-quorum or "
+                    "uncorroborated pair (every pair at quorum on the census's AS-IS counts AND "
+                    "corroborated on the counted votes' per-class rollup)"
+                ),
+                next_action=(
+                    "call tally_rank(run_id) — the tally path (R12's DONE; a standing correction "
+                    "can still SAFE HALT it — the census-vs-weighted seam, named and carried)"
+                ),
+            )
         for pair in queue:
             count = census.per_pair_counts[pair]
             if count < manifest.quorum or missing_classes(corroborations.get(pair, {})):
```
## Reported by togo — 2026-11-30T17:09:09Z

PIECE 13 [LEG 2]: the manifest's wiring — RunManifest's seventh field, register_run's param, the register factory's pass, the load's carry.

```diff
--- a/src/prioritree/registry.py
+++ b/src/prioritree/registry.py
@@ -84,8 +84,9 @@
     run_id: str
     items: tuple[ItemRow, ...]
     operator: OperatorDeclaration
     quorum: int
     registered_at: str
+    ask_policy: dict[str, int | str] | None = None
 
 
 class RegistryRefusedError(Exception):
@@ -322,7 +322,8 @@
     def register_run(
         self,
         items: Sequence[Sequence[str] | ItemRow],
         operator: OperatorDeclaration,
         quorum: int = 1,
+        ask_policy: dict[str, int | str] | None = None,
     ) -> tuple[str, RunManifest, int]:
         """Register the run: validate the payload, mint RUN-{####}, freeze it.
@@ -352,12 +352,13 @@
         # The mint + the copy-in freeze, in one synchronous act.
         run_id = _mint_run_id(len(self._manifests))
         frozen_rows = tuple(ItemRow(id=item_id, label=label) for item_id, label in rows)
         manifest = RunManifest(
             run_id=run_id,
             items=frozen_rows,
             operator=OperatorDeclaration(id=op_id, question=op_question, verdicts=frozenset(op_verdicts)),
             quorum=quorum_value,
             registered_at=datetime.now(UTC).isoformat(timespec="microseconds"),
+            ask_policy=ask_policy,
         )
         self._manifests[run_id] = manifest
         return run_id, manifest, len(self._manifests)
--- a/src/prioritree/run_store.py
+++ b/src/prioritree/run_store.py
@@ -665,7 +665,7 @@
         Provenance: run-store-brief §1 (the register factory), §2 (the
         file-name mint, the manifest line written ONCE), §3 (the two id
         spaces), Q-cli-persistence, G-RUN-STORE condition 2.
         """
         session = Session(Registry())
-        run_id, manifest, _count = session.register_run(items, operator, quorum)
+        run_id, manifest, _count = session.register_run(items, operator, quorum, ask_policy)
         store_home.mkdir(parents=True, exist_ok=True)
         run_file = store_home / f"{_RUN_FILE_PREFIX}{cls._scan_next_run_number(store_home):04d}{_RUN_FILE_SUFFIX}"
         persist = cls(session, run_id, run_file, manifest)
@@ -763,7 +763,7 @@
                 next_action=_repair_path(run_file),
             )
         manifest_line = lines[0]
-        _ask_policy = _read_ask_policy_field(manifest_line, manifest_position, run_file)
+        ask_policy = _read_ask_policy_field(manifest_line, manifest_position, run_file)
         manifest_run_id = _require_str_field(manifest_line, "run_id", manifest_position, run_file)
         manifest_items = _require_items_field(manifest_line, manifest_position, run_file)
         operator_object = _require_operator_field(manifest_line, manifest_position, run_file)
@@ -812,7 +812,7 @@
             question=operator_question,
             verdicts=declared_verdicts_set,
         )
-        _new_run_id, manifest, _count = session.register_run(manifest_items, operator, quorum_value)
+        _new_run_id, manifest, _count = session.register_run(manifest_items, operator, quorum_value, ask_policy)
         # The in-order re-casts through the door — the dedup index rebuilt BY
         # the re-casts themselves (the key's members are the eight fields,
         # neither stamp nor id; the file never carries it); a doubled line
```
## Reported by togo — 2026-11-30T17:19:40Z

PIECE 14 [LEG 2]: the door's wiring — Session.register_run's param + delegation

```diff
--- a/src/prioritree/session.py
+++ b/src/prioritree/session.py
@@ -207,6 +207,7 @@
         items: Sequence[Sequence[str] | ItemRow],
         operator: OperatorDeclaration,
         quorum: int = 1,
+        ask_policy: dict[str, int | str] | None = None,
     ) -> tuple[str, RunManifest, int]:
         """Register the run — verbatim delegation to the registry, wrapped.
 
@@ -226,7 +227,7 @@
         delegation), the five-op interface.
         """
         try:
-            return self._registry.register_run(items, operator, quorum)
+            return self._registry.register_run(items, operator, quorum, ask_policy)
         except RegistryRefusedError as refusal:
             raise VotesRefusedError(
                 expected=refusal.expected,
```
## Reported by togo — 2026-11-30T17:29:25Z

PIECE 15 [LEG 2]: the tally's re-scoped gate — the policy-keyed universe, the validator, coverage_form

```diff
--- a/src/prioritree/tally.py
+++ b/src/prioritree/tally.py
@@ -27,6 +27,7 @@
 from typing import TYPE_CHECKING
 
+from prioritree.derivation import AskPolicy, derive
 from prioritree.policy import missing_classes
 from prioritree.refusal_record import record_refusal
 from prioritree.scheduler import schedule_pairs
@@ -118,3 +119,4 @@
 per_item_ties: Mapping[str, int]
 coverage: CoverageDatum
 algorithm_version: str
+coverage_form: str
@@ -296,6 +298,30 @@
     for neighbors in adjacency.values():
         neighbors.sort()
     return adjacency
 
 
+def _reach(adjacency: Mapping[str, Sequence[str]], start: str) -> set[str]:
+    """Reach — the set of nodes reachable from start over the dominance adjacency.
+
+    Purpose: the tally-time validator's reachability reader — a plain
+    deterministic walk (a stack and a seen set over the dominance graph's
+    own adjacency), answering whether the counted graph carries a directed
+    path from a closure-licensed pair's stronger item to its weaker (the
+    license's own form: an earlier chain item beats the later).
+    Refuses when: never — a pure traversal.
+    Re-run: deterministic — the same (adjacency, start) yields the same set.
+    Touches: nothing — pure over its arguments.
+    Provenance: pilot.md §4 (the tally-time validator), the
+    decision-optimization effort, packet synthesize/pilot-patch.
+    """
+    seen: set[str] = {start}
+    stack: list[str] = [start]
+    while stack:
+        for neighbor in adjacency[stack.pop()]:
+            if neighbor not in seen:
+                seen.add(neighbor)
+                stack.append(neighbor)
+    return seen
+
+
 def _find_cycle(ids: Sequence[str], preference: Mapping[Pair, tuple[int, int]]) -> tuple[tuple[str, str], ...]:
@@ -506,4 +532,44 @@
     # (1) THE WEIGHTING PASS — the run filter, then the exclusion set E.
     ids = tuple(row.id for row in manifest.items)
-    expected_pairs = schedule_pairs(ids)
+    # THE POLICY-KEYED UNIVERSE — the manifest's ask_policy present: the
+    # expected universe = the derivation's counted set (the ask_order + the
+    # sampled pairs; the closure-licensed skips EXCLUDED from the gate's
+    # demand — the re-scoped coverage); absent: the legacy full C(n,2)
+    # universe UNCHANGED (byte-identical, the additive law — pilot.md §4).
+    ask_policy = manifest.ask_policy
+    if ask_policy is None:
+        expected_pairs = schedule_pairs(ids)
+        coverage_form = "full-v1"
+        derived = None
+    else:
+        policy = AskPolicy(
+            kind=ask_policy["kind"],
+            s=ask_policy["s"],
+            seed=ask_policy["seed"],
+            manifest_order=ids,
+        )
+        derived = derive(
+            frozenset(ids),
+            ask_policy["seed"],
+            policy,
+            [
+                {
+                    "vote_id": record.vote_id,
+                    "run_id": record.run_id,
+                    "pair": (record.pair.item_a, record.pair.item_b),
+                    "winner": record.winner,
+                    "comparator_id": record.comparator_id,
+                    "comparator_class": record.comparator_class,
+                    "supersedes": record.supersedes,
+                }
+                for record in vote_log
+            ],
+        )
+        licensed = {
+            pair for pair, license_kind in derived.license_classes.items() if license_kind == "closure-licensed"
+        }
+        expected_pairs = tuple(
+            pair for pair in schedule_pairs(ids) if (pair.item_a, pair.item_b) not in licensed
+        )
+        coverage_form = "spine-sampled-v1"
     counted = _counted_records(manifest, vote_log)
@@ -511,4 +577,27 @@
     # (2) THE COUNTING PASS — the weighted counts, the positional mapping.
     state = _count_votes(ids, expected_pairs, counted)
 
+    # (3b) THE TALLY-TIME VALIDATOR — the policy-keyed gate's own pre-leg:
+    # every closure-licensed pair checked for a directed path in the counted
+    # graph (the derivation's own license map re-derived at the tally — the
+    # same pure call the session uses); a dressed license (a licensed pair
+    # whose license the counted graph contradicts) → the three-part refusal,
+    # the gate halts — never cured by voting.
+    if derived is not None:
+        adjacency = _dominance_adjacency(ids, state.preference)
+        unpathed = [
+            pair
+            for pair, license_kind in sorted(derived.license_classes.items())
+            if license_kind == "closure-licensed"
+            and pair[1] not in _reach(adjacency, pair[0])
+        ]
+        if unpathed:
+            raise TallyRefusedError(
+                expected="every closure-licensed pair pathed in the counted graph",
+                found=(
+                    "dressed licenses (unpathed): "
+                    + ", ".join(f"({item_a}, {item_b})" for item_a, item_b in unpathed)
+                ),
+                next_action="a validator failure is a derivation bug — never cured by voting",
+            )
 
     # (3) THE COVERAGE GATE — before the score (division safety).
@@ -569,4 +658,5 @@
             done=True,
         ),
         algorithm_version=TALLY_ALGORITHM,
+        coverage_form=coverage_form,
     )
```
## Reported by togo — 2026-11-30T17:39:30Z

PIECE 16 [LEG 2]: policy's docstring — the floor's told re-scope

```diff
--- a/src/prioritree/policy.py
+++ b/src/prioritree/policy.py
@@ -76,6 +76,13 @@
     superseded vote's class never corroborates); the missing set = the
     vocabulary minus the classes with count >= 1; EMPTY when the pair
     corroborates (the gate's pass form).
+    The floor's told re-scope (the pilot's spine-sampled-v1 coverage):
+    the predicate itself UNCHANGED -- the pure per-pair law stands; the
+    coverage re-scopes the UNIVERSE the consumers iterate, never the
+    predicate: the counted pairs (the spine's asked pairs WITH the
+    verify-samples) carry the per-pair law whole, the closure-licensed
+    skips WAIVED and told so, audited at the s-sample -- the "WITH"
+    form, never "iff".
     Refuses when: never -- a pure predicate; the HALT is the tally gate's
     own act (TallyRefusedError there, never a second grammar here); class
     vocabulary membership a CITED PRECONDITION (cast_vote's write gate the
```
## Reported by togo — 2026-11-30T17:47:01Z

PIECE 17 [LEG 2]: the register's opt-in knob at the three surfaces

```diff
--- a/src/prioritree/cli.py
+++ b/src/prioritree/cli.py
@@ -60,12 +60,18 @@
 FLAG_OPERATOR_ID: Final[str] = "--operator-id"
 FLAG_QUESTION: Final[str] = "--question"
 FLAG_QUORUM: Final[str] = "--quorum"
+FLAG_ASK_POLICY: Final[str] = "--ask-policy"
+FLAG_S: Final[str] = "--s"
 FLAG_SEED: Final[str] = "--seed"
 FLAG_NOTES: Final[str] = "--notes"
 FLAG_SUPERSEDES: Final[str] = "--supersedes"
 FLAG_SWAP: Final[str] = "--swap"
 FLAG_PRESENTATION_ORDER: Final[str] = "--presentation-order"
 FLAG_HOME: Final[str] = "--home"
+# The register knob's ask-policy tokens (pilot.md §2 — the opt-in spine):
+# the CLI's kind token and the wire's kind constant it maps to.
+ASK_POLICY_SPINE: Final[str] = "spine"
+ASK_POLICY_KIND: Final[str] = "binary-insertion-spine"
 
 # The separators: the register token's id/label split (FIRST colon — labels
 # may contain colons, ids may not, the accepted cost named) and the report
@@ -148,7 +154,9 @@
     AFTER-subcommand placement: argparse hands off at the subcommand token, a
     global-before flag dies after it — the footgun named, the alternative
     priced); register: items nargs="+" + --operator-id/--question required +
-    --quorum type=int default 1; next: run_id + --seed type=int default None +
+    --quorum type=int default 1 + --ask-policy default None + --s type=int
+    default 10 + --seed type=int default None (the opt-in spine knob,
+    pilot.md §2); next: run_id + --seed type=int default None +
     --swap; vote: run_id, item_a, item_b, winner, comparator_id, comparator_class
     positionals + --notes/--supersedes default None + --presentation-order
     (default canonical); state and tally: run_id.
@@ -199,6 +207,23 @@
         default=1,
         help="votes per pair; coverage = quorum AND corroboration (>=1 human AND >=1 llm per pair) (default: 1)",
     )
+    register_parser.add_argument(
+        FLAG_ASK_POLICY,
+        default=None,
+        help="the ask policy's kind token (spine); absent: the legacy full schedule (default: absent)",
+    )
+    register_parser.add_argument(
+        FLAG_S,
+        type=int,
+        default=10,
+        help="the verify-sample draw count, used only with --ask-policy (default: 10)",
+    )
+    register_parser.add_argument(
+        FLAG_SEED,
+        type=int,
+        default=None,
+        help="the draw's seed, used only with --ask-policy (default: the door mints derive_seed(run_id) at register)",
+    )
     next_parser = subparsers.add_parser(
         NEXT, parents=[parent], help="serve the next open pair (under-quorum or uncorroborated)",
     )
@@ -280,13 +305,23 @@
         if not separator:
             parser.error(f"each item token the id:label form (split on the FIRST colon) — got {token!r}")
         parsed_items.append((item_id, label))
+    ask_policy: dict[str, int | str] | None = None
+    policy_token = cast("str | None", args.ask_policy)
+    if policy_token is not None:
+        if policy_token != ASK_POLICY_SPINE:
+            parser.error(f"the --ask-policy token {ASK_POLICY_SPINE!r} alone is legal — got {policy_token!r}")
+        ask_policy = {"kind": ASK_POLICY_KIND, "s": cast("int", args.s)}
+        if args.seed is not None:
+            ask_policy["seed"] = cast("int", args.seed)
     home = cast("Path", args.home)
     with Lock(home):
         persist = Persist.register(
             home,
             parsed_items,
             OperatorDeclaration(id=cast("str", args.operator_id), question=cast("str", args.question)),
             cast("int", args.quorum),
+            ask_policy,
         )
     _report(persist.run_id)
     return EXIT_OK
--- a/src/prioritree/service.py
+++ b/src/prioritree/service.py
@@ -66,12 +66,12 @@
 import logging
 import os
 from dataclasses import asdict, replace
-from typing import TYPE_CHECKING, Annotated, Final, cast
+from typing import TYPE_CHECKING, Annotated, Final, Literal, cast
 
 from fastapi import Depends, FastAPI, Request
 from fastapi.exceptions import RequestValidationError
 from fastapi.responses import JSONResponse
-from pydantic import BaseModel
+from pydantic import BaseModel, Field
 from starlette.exceptions import HTTPException as StarletteHTTPException
 
 from prioritree.key_store import KeyRecord, KeyStore, render_boot_marker, resolve_auth_mode, resolve_keys_home
@@ -149,6 +149,31 @@
 _WEB_LANE_DIGEST: Final[str] = hashlib.sha256(_WEB_KEY_PRESENT.encode()).hexdigest() if _WEB_KEY_PRESENT else ""
 
 
+class AskPolicyBody(BaseModel):
+    """AskPolicyBody — the register wire's ask-policy object: the spine's kind, the draw count, the draw seed.
+
+    Purpose: carry the register body's optional ask_policy member in the
+    manifest's own seventh-key shape — kind (the spine's one legal class, a
+    closed vocabulary policed at the schema: the door's register writes the
+    policy verbatim, the load pre-pass the grammar's cited home), s (the
+    verify-sample draw count, >= 1, default 10 — the pilot's own form), and
+    seed (the draw's seed; ABSENT the door mints derive_seed(run_id) at the
+    register act, written ONCE; PRESENT the caller's seed rides verbatim).
+    Refuses when: never in Python — the VALIDATION is the model's own: a kind
+    outside the spine's class, a mistyped member, or s below 1 raises
+    RequestValidationError at FastAPI's door, re-badged to 400 by the
+    app-level handler (the malformed request's own status).
+    Re-run: idempotent — a value type; the same bytes construct the same model.
+    Touches: nothing — a request model (Pydantic's own validation).
+    Provenance: pilot.md §2 (the seventh key's exact shape + the register
+    surface's opt-in ruling), Q-service-routes, G-SERVICE-FACE.
+    """
+
+    kind: Literal["binary-insertion-spine"] = "binary-insertion-spine"
+    s: int = Field(ge=1, default=10)
+    seed: int | None = None
+
+
 class RegisterRunRequest(BaseModel):
     """RegisterRunRequest — the register wire body: the items, the operator, the question, the quorum.
 
@@ -175,6 +200,7 @@
     operator_id: str
     question: str
     quorum: int = 1
+    ask_policy: AskPolicyBody | None = None
 
 
 class CastVoteRequest(BaseModel):
@@ -495,8 +521,13 @@
     """
     seam = cast("Serialize", request.app.state.seam)
     operator = OperatorDeclaration(id=body.operator_id, question=body.question)
+    ask_policy: dict[str, int | str] | None = None
+    if body.ask_policy is not None:
+        ask_policy = {"kind": body.ask_policy.kind, "s": body.ask_policy.s}
+        if body.ask_policy.seed is not None:
+            ask_policy["seed"] = body.ask_policy.seed
     try:
-        stem = seam.register(body.items, operator, body.quorum)
+        stem = seam.register(body.items, operator, body.quorum, ask_policy)
     except StoreRefusedError as refusal:
         return JSONResponse(status_code=404, content=render_refusal(refusal))
     except VotesRefusedError as refusal:
--- a/src/prioritree/service_store.py
+++ b/src/prioritree/service_store.py
@@ -107,6 +107,7 @@
         items: Sequence[Sequence[str] | ItemRow],
         operator: OperatorDeclaration,
         quorum: int = 1,
+        ask_policy: dict[str, int | str] | None = None,
     ) -> str:
         """Register the run under the file lock outermost — the whole mkdir-scan-mint-write in one acquire.
 
@@ -129,7 +130,7 @@
         G-SERVICE-STORE.
         """
         with Lock(self._store_home), self._lock:
-            return Persist.register(self._store_home, items, operator, quorum).run_id
+            return Persist.register(self._store_home, items, operator, quorum, ask_policy).run_id
 
     def serve(self, run_id: str, seed: int | None = None) -> tuple[str, str, int]:
         """Serve the next open pair under the file lock outermost — the load and the read in one acquire.
--- a/src/prioritree/mcp_server.py
+++ b/src/prioritree/mcp_server.py
@@ -145,16 +145,35 @@
 server = OunceServer(name="prioritree", **compose_door_kwargs())
 
 
+class AskPolicyBody(BaseModel):
+    """AskPolicyBody -- the register tool's ask-policy object: the spine's kind, the draw count, the draw seed."""
+
+    kind: Literal["binary-insertion-spine"] = Field(
+        default="binary-insertion-spine",
+        description="The ask policy's kind -- 'binary-insertion-spine' (the binary-insertion spine).",
+    )
+    s: int = Field(
+        ge=1,
+        default=10,
+        description="The verify-sample draw count over the closure-licensed skips (default: 10).",
+    )
+    seed: int | None = Field(
+        default=None,
+        description="The draw's seed; omitted, the door mints derive_seed(run_id) at register.",
+    )
+
+
 class RegisterInput(BaseModel):
-    """RegisterInput -- the register tool's body: the items as bare ids, the operator, the quorum."""
+    """RegisterInput -- the register tool's body: the items as bare ids, the operator, the quorum, the optional ask policy."""
 
     items: list[str] = Field(
         min_length=2,
         description="The items to rank, one id per entry; at least two, all unique, none empty",
     )
     quorum: int = Field(ge=1, default=1)
     operator_id: str = Field(min_length=1)
     question: str = Field(min_length=1)
+    ask_policy: AskPolicyBody | None = None
 
     @field_validator("items")
     @classmethod
@@ -526,11 +545,21 @@
     mints a NEW run -- the idempotency replay covers a retried identical
     call within a session; a deliberately changed list is a new run.
+    ask_policy optional: the sitting's opt-in composed ask set -- the flat
+    object {kind: "binary-insertion-spine", s: the verify-sample draw count
+    (default 10), seed: the draw's seed (omitted, the door mints
+    derive_seed(run_id) at register)}; omitted, the legacy full schedule
+    (every pair asked).
     """
+    ask_policy: dict[str, int | str] | None = None
+    if body.ask_policy is not None:
+        ask_policy = {"kind": body.ask_policy.kind, "s": body.ask_policy.s}
+        if body.ask_policy.seed is not None:
+            ask_policy["seed"] = body.ask_policy.seed
     try:
         stem = _seam.register(
             [(item_id, item_id) for item_id in body.items],
             OperatorDeclaration(id=body.operator_id, question=body.question),
             body.quorum,
+            ask_policy,
         )
     except (StoreRefusedError, VotesRefusedError) as refusal:
         raise _refuse(refusal) from refusal
--- a/src/prioritree/run_store.py
+++ b/src/prioritree/run_store.py
@@ -37,6 +37,7 @@
 
 from prioritree.refusal_record import record_refusal
 from prioritree.registry import OperatorDeclaration, Registry
+from prioritree.scheduler import derive_seed
 from prioritree.session import Session
 from prioritree.votes import (
     COMPARATOR_CLASSES,
@@ -681,8 +682,18 @@
             "quorum": manifest.quorum,
             "registered_at": manifest.registered_at,
         }
-        if ask_policy is not None:
-            manifest_line["ask_policy"] = ask_policy
+        if ask_policy is not None:
+            # The seed's mint (pilot.md §2): a policy riding without a seed —
+            # every surface's absent-knob form — takes the reserved seam's own
+            # resolved value, derive_seed(run_id), minted ONCE here at the
+            # register act (the one place the door's run_id is known before
+            # the single write); the in-place fill reaches the registry's
+            # manifest (the same dict object) and the written line alike, so
+            # the load pre-pass always finds the concrete int its grammar
+            # demands.
+            if "seed" not in ask_policy:
+                ask_policy["seed"] = derive_seed(run_id)
+            manifest_line["ask_policy"] = ask_policy
         persist._append_line(
             manifest_line,
             expected="the manifest line durable on disk at register_run's return (the single write, once)",
```

THE SEED'S RULING (pilot.md §2, the brief's shape deciding the dispatch's open question): the seed is AUTO-MINTED, never required — "seed the reserved seam's resolved value — derive_seed(run_id) minted at register, written ONCE"; the brief's CLI knob list carries no --seed, and the pilot's own run registers with the knob alone. The surfaces cannot mint it (the door's run_id unknown pre-register; re-derivation refused at every tier), so the mint lands at the register act's one place the run_id is in hand before the single write — Persist.register — with the ABSENT-KEY form as the mint's signal (the landed door's dict[str, int | str] contract held whole, no None values ever in flight; the written line always carries the concrete int the load pre-pass demands). The --seed knob at every surface is the caller's override; the seam's widening (Serialize.register) is the shared throat both wire surfaces' pass-through physically rides.
## Reported by togo — 2026-11-30T19:09:26Z

PIECE 20 [LEG 3]: the run store's 2 arcs — the key's grammar refusal, the six-key back-compat

```diff
--- a/tests/test_run_store.py
+++ b/tests/test_run_store.py
@@ -329,3 +329,62 @@
     with pytest.raises(StoreRefusedError) as info:
         Persist.load(store_home, store.run_id)
     assert "presentation_order" in str(info.value)
+
+
+def test_manifest_seventh_key_grammar(tmp_path: Path) -> None:
+    """A malformed ask_policy on the manifest line refuses at load — the grammar ThreePart-shaped.
+
+    The wrong kind, the s below 1, the mistyped member — each hand-written policy
+    refusing with the grammar named (expected), the line named (found), the repair (next).
+    """
+    store_home = tmp_path / "runs"
+    store = _register(store_home)
+    run_file = store_home / f"{store.run_id}.jsonl"
+    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
+    # The malformed policies — hand-written onto the manifest line (the register never wrote them).
+    malformed = [
+        # The wrong kind — the legal kind named in the expected.
+        ({"kind": "full-enumeration", "s": 10, "seed": 1}, "binary-insertion-spine"),
+        # The s below 1 — the floor named in the expected.
+        ({"kind": "binary-insertion-spine", "s": 0, "seed": 1}, "int >= 1"),
+        # The mistyped member — the seed a string, the integer grammar named.
+        ({"kind": "binary-insertion-spine", "s": 10, "seed": "1"}, "JSON integer"),
+    ]
+    for policy, grammar in malformed:
+        entries[0]["ask_policy"] = policy
+        run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))
+        with pytest.raises(StoreRefusedError) as info:
+            Persist.load(store_home, store.run_id)
+        message = str(info.value)
+        # The three-part refusal — expected, found, next — the manifest line named in the found.
+        assert "expected:" in message
+        assert "found:" in message
+        assert "next:" in message
+        assert "line 1" in message
+        assert grammar in message
+
+
+def test_backcompat_six_key_legacy(tmp_path: Path) -> None:
+    """A legacy six-key manifest (no ask_policy) loads the run whole — the additive law's proof.
+
+    The register knob absent means the line carries no key; the load replays
+    the legacy full schedule byte-identically.
+    """
+    store_home = tmp_path / "runs"
+    store = _register(store_home)
+    store.cast(("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
+    store.cast(("a", "b"), "prefer-a", comparator_id="y", comparator_class="llm")
+    run_file = store_home / f"{store.run_id}.jsonl"
+    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
+    # The register knob ABSENT — the manifest line carries no key: the six-key legacy form, the honest default.
+    assert "ask_policy" not in entries[0]
+    before = store.census()
+    reloaded = Persist.load(store_home, store.run_id)
+    after = reloaded.census()
+    # The round trip byte-identical — the maps and every clock-free cast field, the absent key never a divergence.
+    assert after.per_pair_counts == before.per_pair_counts
+    assert after.per_item_counts == before.per_item_counts
+    for pre, post in zip(before.vote_log, after.vote_log, strict=True):
+        assert _clock_free(post) == _clock_free(pre)
+    # The legacy behavior — the full C(3,2) enumeration's next open pair served.
+    assert reloaded.serve() == ("a", "c", 0)
```
## Reported by togo — 2026-11-30T19:14:21Z

PIECE 19 [LEG 3]: the session's 2 arcs — the DONE's WITH form, the spine-order walk

```diff
--- a/tests/test_session.py
+++ b/tests/test_session.py
@@ -260,3 +260,57 @@
     assert record.pair == _AB_PAIR
     assert record.winner == "prefer-b"
     assert record.presentation_order == "swapped"
+
+
+def test_done_signal_rescoped_string() -> None:
+    """The spine-policy DONE's expected carries the WITH form — the derived counted set, never the queue's length."""
+    session = _session()
+    run_id, _manifest, _count = session.register_run(
+        [("a", "one"), ("b", "two"), ("c", "three"), ("d", "four")],
+        operator=_declaration(),
+        quorum=1,
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
+    )
+    # The spine's four asked pairs as the walk serves them (the prefer-a
+    # stream settles the chain a > b > c > d); the fifth counted pair is
+    # the s=1 verify-sample drawn from the closure-licensed skips.
+    for pair in (("a", "b"), ("b", "c"), ("b", "d"), ("c", "d")):
+        assert session.next_pair(run_id) == (pair[0], pair[1], 0)
+        session.cast_vote(run_id, pair, "prefer-a", comparator_id="x", comparator_class="human")
+        session.cast_vote(run_id, pair, "prefer-a", comparator_id="x", comparator_class="llm")
+    with pytest.raises(ExhaustedQueue) as exc_info:
+        session.next_pair(run_id)
+    assert exc_info.value.expected == (
+        "all 5 counted pairs (the spine's asked pairs WITH the verify-samples) at quorum k=1 AND "
+        "corroborated (>=1 human AND >=1 llm per pair); the licensed skips waived at the floor's "
+        "per-pair law, audited at the s-sample"
+    )
+    # The WITH form's proof: 8 votes over the 4 spine-asked pairs — the 5th
+    # counted pair (the verify-sample) never asked, the waived skip never served.
+    assert len(session.read_vote_state(run_id).vote_log) == 8
+
+
+def test_serve_walk_spine_order() -> None:
+    """The spine-policy walk serves the derivation's ask_order — the spine's probes, never the id-sorted schedule."""
+    session = _session()
+    run_id, _manifest, _count = session.register_run(
+        [("a", "one"), ("b", "two"), ("c", "three"), ("d", "four")],
+        operator=_declaration(),
+        quorum=1,
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 11},
+    )
+    # The ties hold every probe's verdict None, so the derivation's ask_order
+    # stays fixed across calls — the served sequence IS the spine's probe
+    # order: ("a", "b"), ("a", "c"), ("b", "c"), ("b", "d"), ("c", "d").
+    for pair in (("a", "b"), ("a", "c"), ("b", "c"), ("b", "d"), ("c", "d")):
+        assert session.next_pair(run_id) == (pair[0], pair[1], 0)
+        # The census-aware pick preserved at the spine's head: the human-only
+        # cast leaves the pair at raw quorum yet UNCORROBORATED — re-served.
+        session.cast_vote(run_id, pair, "tie", comparator_id="x", comparator_class="human")
+        assert session.next_pair(run_id) == (pair[0], pair[1], 1)
+        session.cast_vote(run_id, pair, "tie", comparator_id="x", comparator_class="llm")
+    with pytest.raises(ExhaustedQueue):
+        session.next_pair(run_id)
+    # Never the id-sorted full schedule: its third pair ("a", "d") is never
+    # served — closure-licensed, drawn as the s=1 verify-sample, zero votes.
+    assert session.read_vote_state(run_id).per_pair_counts[Pair(item_a="a", item_b="d")] == 0
```
## Reported by togo — 2026-11-30T19:43:48Z

PIECE 18 [LEG 3]: the tally arc 1 of 3 — the dressed license caught

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -563,3 +563,33 @@
     assert result.per_item_wins == {"a": 1, "b": 1}
     assert result.per_item_losses == {"a": 1, "b": 1}
     assert result.coverage.done is True
+
+
+def test_validator_catches_dressed_license() -> None:
+    """A closure-licensed pair the counted graph cannot path — the validator's refusal, the pair named."""
+    manifest = dataclasses.replace(
+        _manifest(["a", "b", "c", "d", "e", "f", "g", "h"]),
+        ask_policy={"kind": "binary-insertion-spine", "s": 10, "seed": 11},
+    )
+    # The spine's eleven probe votes settle the chain a > b > c > d > h > e > f > g
+    # — h placed left of e by the deterministic tie law (its last two probes
+    # unvoted), so h carries no counted edge out while the never-asked pair
+    # (g, h) survives the seed-11 draw closure-licensed: a dressed license.
+    votes = (
+        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
+        _vote("VOTE-0002", _BC_PAIR, PREFER_A),
+        _vote("VOTE-0003", _BD_PAIR, PREFER_A),
+        _vote("VOTE-0004", _CD_PAIR, PREFER_A),
+        _vote("VOTE-0005", Pair(item_a="c", item_b="e"), PREFER_A),
+        _vote("VOTE-0006", Pair(item_a="d", item_b="e"), PREFER_A),
+        _vote("VOTE-0007", Pair(item_a="c", item_b="f"), PREFER_A),
+        _vote("VOTE-0008", Pair(item_a="e", item_b="f"), PREFER_A),
+        _vote("VOTE-0009", Pair(item_a="d", item_b="g"), PREFER_A),
+        _vote("VOTE-0010", Pair(item_a="f", item_b="g"), PREFER_A),
+        _vote("VOTE-0011", Pair(item_a="d", item_b="h"), PREFER_A),
+    )
+    with pytest.raises(TallyRefusedError) as exc_info:
+        tally_votes(manifest, votes)
+    assert exc_info.value.expected == "every closure-licensed pair pathed in the counted graph"
+    assert exc_info.value.found == "dressed licenses (unpathed): (g, h)"
+    assert exc_info.value.next_action == "a validator failure is a derivation bug — never cured by voting"
```
## Reported by togo — 2026-11-30T19:49:40Z

PIECE 18b [LEG 3]: the tally arc 2 of 3 — the served ⊆ declared invariant (the arc's one appending hunk at the file's true bytes — 565 lines, arc 1 not yet landed on the disk, the read the evidence — riding with the import hunk the arc's symbols owe the file's top: no AskPolicy/derive/served_subset_declared/schedule_pairs import exists today, the arc NameError-dead without it, PIECE 12/15's import-hunk precedent, the +1 shift carried into the arc hunk's new-side start per PIECE 15's form; the construction honest to the empty log's true spine — every probe reads None, the tie law places each new item LEFT, the chain settles reverse-sorted at 8 asks over the 5 ids, ("a", "d") and ("a", "e") the never-probed closure-licensed skips, one drawn at the s=1 sample, the re-asks empty at no counted verdict to contradict — the invariant asserted True with its asked/re-asked halves decomposed against schedule_pairs' universe, the coverage asserted exact: the classes' keys = the declared universe, the three ruled kinds alone).

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -18,2 +18,3 @@
+from prioritree.derivation import AskPolicy, derive, served_subset_declared
 from prioritree.registry import ItemRow, OperatorDeclaration, RunManifest
-from prioritree.scheduler import Pair
+from prioritree.scheduler import Pair, schedule_pairs
@@ -563,3 +564,30 @@
     assert result.per_item_wins == {"a": 1, "b": 1}
     assert result.per_item_losses == {"a": 1, "b": 1}
     assert result.coverage.done is True
+
+
+def test_served_subset_declared_invariant() -> None:
+    """The derived schedule's served pairs sit inside the declared universe — the classes covering it exactly."""
+    ids = frozenset({"a", "b", "c", "d", "e"})
+    policy = AskPolicy(
+        kind="binary-insertion-spine",
+        s=1,
+        seed=7,
+        manifest_order=("a", "b", "c", "d", "e"),
+    )
+    # The empty log's honest spine (the pure function needs no run): every probe
+    # reads None — the tie law places each new item LEFT, the chain settles
+    # reverse-sorted at 8 probes asked, the never-probed ("a", "d") and ("a", "e")
+    # closure-licensed with one drawn into the s=1 verify-sample, the re-asks
+    # empty (no counted verdict to contradict).
+    vote_log: list[dict[str, object]] = []
+    schedule = derive(ids, 7, policy, vote_log)
+    declared = {(scheduled.item_a, scheduled.item_b) for scheduled in schedule_pairs(ids)}
+    # The invariant: every asked and re-asked pair inside schedule_pairs' universe.
+    assert served_subset_declared(schedule, ids) is True
+    assert set(schedule.ask_order) <= declared
+    assert set(schedule.re_asks) <= declared
+    # The coverage: the counted + closure-licensed + verify-sampled classes ARE the
+    # declared universe exactly — no pair unclassed, no classed pair outside.
+    assert set(schedule.license_classes) == declared
+    assert set(schedule.license_classes.values()) <= {"counted", "closure-licensed", "verify-sampled"}
```
## Reported by togo — 2026-11-30T20:00:09Z

PIECE 18c [LEG 3]: the tally arc 3 of 3 — the re-scoped universe + legacy byte-identity

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -621,3 +621,54 @@
     assert exc_info.value.expected == "every closure-licensed pair pathed in the counted graph"
     assert exc_info.value.found == "dressed licenses (unpathed): (g, h)"
     assert exc_info.value.next_action == "a validator failure is a derivation bug — never cured by voting"
+
+
+def test_gate_rescoped_universe() -> None:
+    """The policy-keyed gate passes at the spine-sampled universe; the legacy emission the pre-pilot whole."""
+    spine_manifest = dataclasses.replace(
+        _manifest(["a", "b", "c", "d"]),
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
+    )
+    # The spine's four asks (the prefer-a stream settles the chain a > b > c > d)
+    # plus the seed-7 s=1 draw's verify-sample (a, c) — the remaining licensed
+    # skip (a, d) WAIVED at the gate's demand, never voted: ten votes, both
+    # classes on every counted pair, the tally whole at the reduced coverage.
+    spine_votes = (
+        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
+        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0003", _BC_PAIR, PREFER_A),
+        _vote("VOTE-0004", _BC_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0005", _BD_PAIR, PREFER_A),
+        _vote("VOTE-0006", _BD_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0007", _CD_PAIR, PREFER_A),
+        _vote("VOTE-0008", _CD_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0009", _AC_PAIR, PREFER_A),
+        _vote("VOTE-0010", _AC_PAIR, PREFER_A, comparator_class="llm"),
+    )
+    spine = tally_votes(spine_manifest, spine_votes)
+    assert spine.coverage_form == "spine-sampled-v1"
+    assert spine.coverage.done is True
+    assert spine.ranked_groups == (("a",), ("b",), ("c",), ("d",))
+    assert spine.per_item_wins == {"a": 4, "b": 4, "c": 2, "d": 0}
+    assert spine.per_item_losses == {"a": 0, "b": 2, "c": 4, "d": 4}
+    # The re-scoped universe at the datum: the five demanded pairs counted,
+    # the waived (a, d) ABSENT from the coverage's own maps.
+    assert spine.coverage.pair_counts == {_AB_PAIR: 2, _AC_PAIR: 2, _BC_PAIR: 2, _BD_PAIR: 2, _CD_PAIR: 2}
+    assert set(spine.coverage.pair_class_counts) == {"a|b", "a|c", "b|c", "b|d", "c|d"}
+    legacy = tally_votes(_manifest(["a", "b", "c", "d"]), _perfect_order_votes())
+    # The additive law's proof at the emission: the six-key run's whole the
+    # pre-pilot known answer byte-identical — the full schedule's twelve votes,
+    # every pre-pilot field unchanged, "full-v1" the lone new byte.
+    assert legacy.coverage_form == "full-v1"
+    assert legacy.ranked_groups == (("a",), ("b",), ("c",), ("d",))
+    assert legacy.per_item_wins == {"a": 6, "b": 4, "c": 2, "d": 0}
+    assert legacy.per_item_losses == {"a": 0, "b": 2, "c": 4, "d": 6}
+    assert legacy.algorithm_version == TALLY_ALGORITHM
+    assert legacy.coverage.pair_counts == {
+        _AB_PAIR: 2,
+        _AC_PAIR: 2,
+        _AD_PAIR: 2,
+        _BC_PAIR: 2,
+        _BD_PAIR: 2,
+        _CD_PAIR: 2,
+    }
```
