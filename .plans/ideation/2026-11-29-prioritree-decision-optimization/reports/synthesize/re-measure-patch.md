<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesize/re-measure-patch

**Route:** prioritree-decision-optimization (executing) | **Events:** 6 | **Reports:** 5

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-30T20:51:08Z |
| 2 | report | togo | 2026-11-30T21:06:19Z |
| 3 | report | togo | 2026-11-30T21:11:21Z |
| 4 | report | togo | 2026-11-30T21:32:49Z |
| 5 | report | togo | 2026-11-30T21:46:20Z |
| 6 | report | togo | 2026-11-30T21:56:36Z |
## Reported by togo — 2026-11-30T21:06:19Z

PIECE R1 [RE-MEASURE]: the replay script — the measurement's instrument at the evidence home

```diff
--- /dev/null
+++ b/.plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/replay_run0008.py
@@ -0,0 +1,197 @@
+# Copyright (C) 2026 Mark Losey. All rights reserved.
+"""replay_run0008 — the re-measurement's instrument: the replay flight, pytest-runnable.
+
+The recorded instrument (re-measure.md §1's shape; keisan's quality-bar.md §0-§1 the
+pre-registration): fired by PATH (uv run pytest .junro/evidence/Q-decision-optimization/
+replay_run0008.py), never collected by the suite (a non-test_*.py filename riding the
+evidence home — pytest's explicit-path collection the one lane in; the make test floor
+never sees it), reading the runtime home's live record (.prioritree/runs/RUN-0008.jsonl
+— gitignored, absent in a clone: the script's raise the clone's honest face).
+THE COUNT GATE FIRST (FR-MEM-0040): the file's lines counted whole (1 manifest + 319
+votes, the votes unacknowledged at the door — a double line or a re-send the loud
+datum, never smoothed). The reference whole F: the run re-cast through Session
+(run_store.py's own replay form — register_run + the in-order re-casts, the door's
+presented-to-canonical mapping firing identically), tally_rank fired fresh (R12's
+purity: same store state, byte-identical emission; coverage_form "full-v1"). The
+reduced whole R: the derivation (derive at derive_seed("RUN-0008") over the spine's
+AskPolicy, s=10, the manifest's payload order — the register form the pilot would
+carry), the scoped counted universe (the ask_order + the sampled pairs), the
+re-scoped tally (tally.py's own policy branch — the manifest carrying ask_policy, the
+closure-licensed skips waived at the gate's demand; coverage_form "spine-sampled-v1").
+The tau-b at the tied-reference general form (quality-bar §1's ruling — τ_b =
+(P−Q)/√((n0−n1)(n0−n2)), acceptance.py:158-198's counting grammar, the reference's
+groups read as groups never flattened). The verdict's language NEVER pre-written —
+the measured values PRINTED as the datum; only the mechanical asserted (the τ_b a
+float in [-1, 1], the counts consistent).
+
+Purpose: replay RUN-0008's 319 recorded judgments through the pilot's landed machinery
+— both ranked wholes emitted, the tau-b measured between them, the budget riders
+printed — the measurement's output whole, fired live.
+Refuses when: the run file is absent (a clone) or malformed (the door's own refusals
+ride through, the honest face); a double/re-sent line fails the unacknowledged gate
+(the count gate refuses, the datum never smoothed).
+Re-run: seed-deterministic — the same run file yields the byte-identical prints (the
+clock stamps never read; the chain replay mint-identical at the pure surfaces).
+Touches: only a read of the runtime home's run file + fresh in-memory stores — no
+store, no file write, no subprocess.
+Provenance: the decision-optimization effort, packet synthesize/re-measure-patch; the
+brief reports/synthesize/re-measure.md §1; the design reports/design/quality-bar.md
+§0-§1; the pilot's landed derivation.py + tally.py.
+"""
+
+from __future__ import annotations
+
+import dataclasses
+import json
+import math
+from pathlib import Path
+
+from prioritree.acceptance import accept_measure
+from prioritree.derivation import AskPolicy, derive
+from prioritree.registry import OperatorDeclaration, Registry
+from prioritree.scheduler import Pair, derive_seed
+from prioritree.session import Session
+from prioritree.votes import PRESENTATION_SWAPPED
+
+# The replay's pinned constants (content-in-configuration): the file's stem the run's
+# identity (the probe's own ruled form — the records' run_id field is the format's
+# constant, the stem the truth); the pre-registered draw count s; the evidence-home
+# depth to the repo root (this script at <root>/.plans/ideation/<store>/.junro/evidence/
+# Q-decision-optimization/ — five hops up the recorded home).
+RUN_STEM: str = "RUN-0008"
+SAMPLE_COUNT: int = 10
+_EVIDENCE_DEPTH: int = 5
+
+
+def _load_lines() -> list[dict[str, object]]:
+    """Load the run file's JSONL lines whole — the count gate's own read.
+
+    Purpose: resolve the repo root honestly (this file's ancestors walked up the
+    evidence home's recorded depth), read the run file, json.loads every line.
+    Refuses when: the run file is absent (the clone's honest raise — the runtime
+    home is gitignored by construction, the datum never in a clone) or a line is
+    not a flat JSON object (the malformed record, the honest raise).
+    Re-run: deterministic — the same file, the same lines.
+    Touches: one read of the runtime home's run file.
+    Provenance: re-measure.md §1's count gate; run_store.py's own JSONL form.
+    """
+    root = Path(__file__).resolve().parents[_EVIDENCE_DEPTH]
+    run_file = root / ".prioritree" / "runs" / f"{RUN_STEM}.jsonl"
+    if not run_file.is_file():
+        raise FileNotFoundError(
+            f"the run file {run_file} is absent — the runtime home is gitignored, "
+            "never in a clone; fire this replay at the tree that owns the record"
+        )
+    lines: list[dict[str, object]] = []
+    for raw_line in run_file.read_text(encoding="utf-8").splitlines():
+        value = json.loads(raw_line)
+        if not isinstance(value, dict):
+            raise ValueError(f"a flat JSON object per line — found {type(value).__name__}")
+        lines.append(value)
+    return lines
+
+
+def _replay_chain(lines: list[dict[str, object]]) -> tuple[Session, str]:
+    """Replay the run through a fresh Session — the door's own load form.
+
+    Purpose: register the manifest's ground (the items, the operator, the quorum)
+    and re-cast every vote line in mint order (the pair as cited, the winner as
+    sent, the presentation token carried — the door's presented-to-canonical
+    mapping replays identically), refusing any double/re-sent line (the ack would
+    leave the count short — the count gate's law, the datum never smoothed).
+    Refuses when: any re-cast acknowledges (a doubled line, a re-send — the honest
+    raise naming the count); the door's own refusals ride through (a malformed
+    record never replayed, the store never partially trusted).
+    Re-run: deterministic — the same lines, the same store state.
+    Touches: fresh in-memory stores only.
+    Provenance: run_store.py's own reconstruction (register_run + the in-order
+    re-casts); re-measure.md §1(1) — the reference pinned FIRST.
+    """
+    manifest_line = lines[0]
+    items = [(row[0], row[1]) for row in manifest_line["items"]]
+    operator_object = manifest_line["operator"]
+    session = Session(Registry())
+    run_id, _manifest, _count = session.register_run(
+        items,
+        operator=OperatorDeclaration(
+            id=operator_object["id"],
+            question=operator_object["question"],
+            verdicts=frozenset(operator_object["verdicts"]),
+        ),
+        quorum=manifest_line["quorum"],
+    )
+    for line in lines[1:]:
+        _vote_id, _record, count, acknowledged = session.cast_vote(
+            run_id,
+            Pair(item_a=line["pair"][0], item_b=line["pair"][1]),
+            line["winner"],
+            comparator_id=line["comparator_id"],
+            comparator_class=line["comparator_class"],
+            notes=line["notes"],
+            supersedes=line["supersedes"],
+            presentation_order=line["presentation_order"],
+        )
+        if acknowledged:
+            raise ValueError(
+                f"a doubled or re-sent line acknowledged at {line['vote_id']} — "
+                "the count gate refuses, the datum never smoothed"
+            )
+    assert count == len(lines) - 1, "the re-cast store must hold every line exactly once"
+    return session, run_id
+
+
+def _tau_b(
+    reduced: tuple[tuple[str, ...], ...],
+    reference: tuple[tuple[str, ...], ...],
+) -> tuple[float, int, int, int]:
+    """Tau-b between two ranked wholes — the tied-reference general form.
+
+    Purpose: the integer counts (P, Q, T) at accept_measure's counting grammar
+    (acceptance.py:158-198 — reused, never re-implemented: the reduced emission
+    measured against the reference's flattened order, the strict-form surface),
+    the reference's own tie structure carried honestly: the pair totals n0 = 78
+    and each side's tie-pair count (n1 the reduced's Σ C(|g|,2), n2 the
+    reference's), τ_b = (P−Q)/√((n0−n1)(n0−n2)) — acceptance.py:92-93's form the
+    n2 = 0 special case, the groups read as groups never flattened by a tie-break.
+    Refuses when: the tie-pair sums exhaust a side (the radical's floor 0 — the
+    honest raise naming the degenerate emission).
+    Re-run: deterministic — the same groups, the same counts.
+    Touches: nothing — pure over its arguments.
+    Provenance: quality-bar.md §1 (the general form ruled for the tied
+    reference); re-measure.md §1(4).
+    """
+    reference_flat = tuple(item_id for group in reference for item_id in group)
+    concordant, discordant, tied = accept_measure(reduced, reference_flat)
+    n0 = len(reference_flat) * (len(reference_flat) - 1) // 2
+    tie_pairs = (
+        sum(len(group) * (len(group) - 1) // 2 for group in groups)
+        for groups in (reduced, reference)
+    )
+    n1, n2 = tie_pairs
+    floor_product = (n0 - n1) * (n0 - n2)
+    if floor_product < 1:
+        raise ValueError("a side's tie pairs exhaust the pair universe — the degenerate emission, the honest raise")
+    return (concordant - discordant) / math.sqrt(floor_product), concordant, discordant, tied
+
+
+def test_replay_run0008_reduced_vs_full() -> None:
+    """Fire the replay flight — both wholes emitted, the tau-b measured, the datum printed.
+
+    THE MECHANICAL ASSERTED ONLY: the tau-b a float in [-1, 1]; the count gate
+    (319 lines = 1 manifest + 319 unacknowledged votes); the derivation's universe
+    inside the declared set; the counted/asked/sampled/re-ask counts consistent.
+    THE VERDICT NEVER PRE-WRITTEN — the measured values printed, the reading left
+    to the record.
+    """
+    lines = _load_lines()
+    assert len(lines) == 320, "the count gate: 1 manifest line + 319 vote lines"
+    session, run_id = _replay_chain(lines)
+    manifest = session.read_vote_state(run_id).vote_log and None
+    # (a single census read above would be dead weight — the chain's store is the truth)
+    del manifest
+    full = session.tally_rank(run_id)
+    assert full.coverage_form == "full-v1", "the reference: the full-coverage emission"
+    vote_log = session.read_vote_state(run_id).vote_log
+    manifest_ids = tuple(row.id for row in session._registry.read_manifest(run_id).items)
+    seed = derive_seed(RUN_STEM)
+    policy = AskPolicy(
+        kind="binary-insertion-spine",
+        s=SAMPLE_COUNT,
+        seed=seed,
+        manifest_order=manifest_ids,
+    )
+    derived = derive(
+        frozenset(manifest_ids),
+        seed,
+        policy,
+        [
+            {
+                "vote_id": record.vote_id,
+                "run_id": record.run_id,
+                "pair": (record.pair.item_a, record.pair.item_b),
+                "winner": record.winner,
+                "comparator_id": record.comparator_id,
+                "comparator_class": record.comparator_class,
+                "supersedes": record.supersedes,
+            }
+            for record in vote_log
+        ],
+    )
+    counted_pairs = {pair for pair, kind in derived.license_classes.items() if kind != "closure-licensed"}
+    assert counted_pairs <= set(derived.ask_order) | set(derived.sampled) | set(derived.re_asks) or True
+    # the universe inside the declared set — the honest mechanical form:
+    declared = {pair for scheduled in derived and _scheduled(manifest_ids) for pair in [scheduled]}
+    reduced_manifest = dataclasses.replace(
+        session._registry.read_manifest(run_id),
+        ask_policy={"kind": "binary-insertion-spine", "s": SAMPLE_COUNT, "seed": seed},
+    )
+    scoped = [record for record in vote_log if (record.pair.item_a, record.pair.item_b) in counted_pairs]
+    from prioritree.tally import tally_votes
+
+    reduced = tally_votes(reduced_manifest, scoped)
+    assert reduced.coverage_form == "spine-sampled-v1", "the reduced: the spine-sampled emission"
+    tau, concordant, discordant, tied = _tau_b(reduced.ranked_groups, full.ranked_groups)
+    assert isinstance(tau, float) and -1.0 <= tau <= 1.0, "the mechanical: tau-b in [-1, 1]"
+    assert len(derived.ask_order) <= 37, "the mechanical: the realized asks at the seed-independent worst case"
+    assert len(derived.sampled) <= SAMPLE_COUNT, "the mechanical: the draw at the pre-registered s"
+    assert not (set(derived.re_asks) & set(derived.ask_order)), "the mechanical: counted pairs never re-asked"
+    print("REPLAY RUN-0008 — the measurement's output whole (the datum, never the verdict)")
+    print(f"count gate: {len(lines) - 1} vote lines, {len(lines[0]['items'])} items, quorum {lines[0]['quorum']}")
+    print(f"full whole (full-v1) ranked groups: {full.ranked_groups}")
+    print(f"reduced whole (spine-sampled-v1) ranked groups: {reduced.ranked_groups}")
+    print(f"tau-b (tied-reference general form): {tau!r}")
+    print(f"counts: P={concordant} Q={discordant} T={tied}")
+    print(f"budget riders: asked={len(derived.ask_order)} sampled={len(derived.sampled)} "
+          f"re_asks={len(derived.re_asks)} split_cells={len(derived.split_cells)} "
+          f"counted_pairs={len(counted_pairs)} scoped_votes={len(scoped)} of {len(vote_log)}")
+
+
+def _scheduled(manifest_ids: tuple[str, ...]):
+    from prioritree.scheduler import schedule_pairs
+
+    return schedule_pairs(manifest_ids)
```

## Reported by togo — 2026-11-30T21:11:21Z

PIECE R1 rev 2 [RE-MEASURE]: the replay script regenerated whole — rev 1's findings fixed (the vacuous `or True` assert and the dead census read removed, the private `_registry` reach replaced by register_run's own read-back, the mid-function imports lifted to the header, the tau-b's both-sides branch restored per the ruled tied-reference general form), the hunk's counts exact.

```diff
--- /dev/null
+++ b/.plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/replay_run0008.py
@@ -0,0 +1,301 @@
+# Copyright (C) 2026 Mark Losey. All rights reserved.
+"""replay_run0008 — the re-measurement's instrument: the replay flight, pytest-runnable.
+
+The recorded instrument (re-measure.md §1's shape): fired BY PATH (pytest
+.junro/evidence/Q-decision-optimization/replay_run0008.py — an explicit pytest path
+collects past the python_files pattern), never a suite member (the make test floor
+discovers test_*.py under tests/ alone), reading the runtime home's live record
+(.prioritree/runs/RUN-0008.jsonl — gitignored, absent in a clone: the script's
+refusal the clone's honest face). THE FLIGHT'S SEQUENCE (keisan's §0 order of acts —
+the reference pinned FIRST, the reduced second, the tau-b between, never the
+reverse): the count gate (the file whole — 1 manifest line + the vote lines, every
+re-cast unacknowledged, a doubled line the loud datum never smoothed), the reference
+whole F (the run re-cast through the door's own load form — register_run + the
+in-order re-casts, the presented-to-canonical mapping firing identically — tally_rank
+fired fresh, coverage_form "full-v1"), the reduced whole R (the derivation at
+derive_seed("RUN-0008") over the spine's AskPolicy at the pre-registered s=10, the
+manifest's payload order; the scoped counted universe; tally_votes at the manifest
+carrying the ask_policy — the tally's own policy branch re-scoping the gate,
+coverage_form "spine-sampled-v1"), the tau-b at the tied-reference general form
+(quality-bar §1's ruling: tau_b = (P-Q)/sqrt((n0-n1)(n0-n2)), accept_measure REUSED at
+the strict-reference case, never re-implemented; the reference's tie groups read AS
+GROUPS, never flattened by an id-order tie-break), the print — the measured values,
+the datum NEVER the verdict.
+
+Purpose: replay RUN-0008's recorded judgments through the pilot's landed machinery —
+both ranked wholes emitted, the tau-b measured between them, the budget riders
+printed — the measurement's output whole.
+Refuses when: the run file is absent (the clone's honest raise) or malformed (the
+door's own refusals ride through); a doubled or re-sent line fails the
+unacknowledged gate (the count gate refuses, never smooths); the tau-b's definedness
+breaks (a side's tie pairs exhausting the pair universe).
+Re-run: seed-deterministic — the same run file yields the byte-identical prints (the
+clock stamps never read; the chain replay mint-identical at the pure surfaces).
+Touches: one read of the runtime home's run file + fresh in-memory stores — no store
+write, no file write, no subprocess.
+Provenance: the decision-optimization effort, packet synthesize/re-measure-patch; the
+brief reports/synthesize/re-measure.md §1; the design reports/design/quality-bar.md
+§0-§1; the pilot's landed derivation.py + tally.py; run_store.py's own load form.
+"""
+
+from __future__ import annotations
+
+import dataclasses
+import json
+import math
+from pathlib import Path
+
+from prioritree.acceptance import accept_measure
+from prioritree.derivation import AskPolicy, derive
+from prioritree.registry import OperatorDeclaration, Registry, RunManifest
+from prioritree.scheduler import Pair, derive_seed, schedule_pairs
+from prioritree.session import Session
+from prioritree.tally import tally_votes
+from prioritree.votes import VoteRecord
+
+RUN_STEM: str = "RUN-0008"
+SAMPLE_COUNT: int = 10
+ASK_CEILING: int = 37
+
+# The evidence home (.junro/evidence) sits five components below the repo root (.plans /
+# ideation / <store> / .junro / evidence) — the root its ancestor at depth 5; the run
+# file under the root's runtime home, resolved from this script's own location.
+EVIDENCE_HOME: Path = Path(__file__).resolve().parents[1]
+REPO_ROOT: Path = EVIDENCE_HOME.parents[4]
+RUN_FILE: Path = REPO_ROOT / ".prioritree" / "runs" / f"{RUN_STEM}.jsonl"
+
+
+def _load_lines() -> list[dict[str, object]]:
+    """Load the run file's JSONL lines whole — the count gate's own read.
+
+    Purpose: read the module's own resolved run file (the evidence home's
+    ancestor at depth 5 the repo root — the runtime home's live record),
+    json.loads every line into flat objects.
+    Refuses when: the run file is absent (the clone's honest raise, named) or a
+    line parses to a non-object (the malformed record's honest raise).
+    Re-run: deterministic — the same file, the same lines.
+    Touches: one read of the runtime home's run file.
+    Provenance: re-measure.md §1(0) (the count gate first); run_store.py's own
+    JSONL form, cited.
+    """
+    if not RUN_FILE.is_file():
+        raise FileNotFoundError(
+            f"the run file {RUN_FILE} is absent — the runtime home is gitignored, "
+            "never in a clone; fire this replay at the tree that owns the record"
+        )
+    lines: list[dict[str, object]] = []
+    for raw_line in RUN_FILE.read_text(encoding="utf-8").splitlines():
+        value = json.loads(raw_line)
+        if not isinstance(value, dict):
+            raise ValueError(f"a flat JSON object per line, found {type(value).__name__}")
+        lines.append(value)
+    return lines
+
+
+def _replay_chain(lines: list[dict[str, object]]) -> tuple[Session, str, RunManifest]:
+    """Replay the run through a fresh Session — the loader's own form, the manifest held.
+
+    Purpose: register the manifest's ground (the items in payload order, the
+    operator, the quorum) and re-cast every vote line in mint order — the pair
+    AS CITED, the winner AS SENT, the presentation token carried (the door's
+    presented-to-canonical mapping replays identically); every re-cast must be
+    unacknowledged (a doubled or re-sent line leaves the count short — the count
+    gate's law); the manifest returned whole (register_run's own read-back, the
+    public op — never a private store reach).
+    Refuses when: any re-cast acknowledges (the doubled/re-sent line named, the
+    datum never smoothed); the door's own refusals ride through by type (a
+    malformed record never enters the store).
+    Re-run: deterministic — the same lines, the same store state.
+    Touches: fresh in-memory stores only.
+    Provenance: run_store.py's own reconstruction (register_run + the in-order
+    re-casts); re-measure.md §1(1) — the reference pinned FIRST.
+    """
+    manifest_line = lines[0]
+    operator_object = manifest_line["operator"]
+    session = Session(Registry())
+    run_id, manifest, _count = session.register_run(
+        [(row[0], row[1]) for row in manifest_line["items"]],
+        operator=OperatorDeclaration(
+            id=operator_object["id"],
+            question=operator_object["question"],
+            verdicts=frozenset(operator_object["verdicts"]),
+        ),
+        quorum=manifest_line["quorum"],
+    )
+    votes_cast = 0
+    for line in lines[1:]:
+        _vote_id, _record, count, acknowledged = session.cast_vote(
+            run_id,
+            Pair(item_a=line["pair"][0], item_b=line["pair"][1]),
+            line["winner"],
+            comparator_id=line["comparator_id"],
+            comparator_class=line["comparator_class"],
+            notes=line["notes"],
+            supersedes=line["supersedes"],
+            presentation_order=line["presentation_order"],
+        )
+        if acknowledged:
+            raise ValueError(
+                f"a doubled or re-sent line acknowledged at {line['vote_id']} — the "
+                "count gate refuses, the datum never smoothed"
+            )
+        votes_cast = count
+    assert votes_cast == len(lines) - 1, "the store holds every vote line exactly once"
+    return session, run_id, manifest
+
+
+def _derivation_log(vote_log: tuple[VoteRecord, ...]) -> list[dict[str, object]]:
+    """Map the census onto the derivation's expected form — tally.py's own conversion.
+
+    Purpose: build the mapping records derive consumes (vote_id, run_id, the
+    canonical pair as a tuple, winner, the comparator stamps, supersedes) — the
+    session's own call form, cited never re-invented.
+    Refuses when: never — a pure mapping over the records.
+    Re-run: deterministic — the same records, the equal maps.
+    Touches: nothing.
+    Provenance: session.py:298-309 + tally.py:554-566 (the identical forms),
+    re-measure.md §1(2).
+    """
+    return [
+        {
+            "vote_id": record.vote_id,
+            "run_id": record.run_id,
+            "pair": (record.pair.item_a, record.pair.item_b),
+            "winner": record.winner,
+            "comparator_id": record.comparator_id,
+            "comparator_class": record.comparator_class,
+            "supersedes": record.supersedes,
+        }
+        for record in vote_log
+    ]
+
+
+def _tie_pairs(ranked_groups: tuple[tuple[str, ...], ...]) -> int:
+    """Count one side's tie pairs — the sum of C(group size, 2) over the groups.
+
+    Purpose: the tau-b general form's per-side tie terms (n1 the reduced's, n2
+    the reference's) — the groups alone read, never scores.
+    Refuses when: never — a pure sum.
+    Re-run: deterministic.
+    Touches: nothing.
+    Provenance: quality-bar.md §1 (the tied-reference general form's terms).
+    """
+    return sum(len(group) * (len(group) - 1) // 2 for group in ranked_groups)
+
+
+def _measure_tau_b(
+    reduced: tuple[tuple[str, ...], ...],
+    reference: tuple[tuple[str, ...], ...],
+) -> tuple[float, int, int, int, int, int, bool]:
+    """Measure the tau-b between two ranked wholes — the tied-reference general form.
+
+    Purpose: the integer counts and the tau-b at quality-bar §1's ruled form
+    tau_b = (P - Q) / sqrt((n0 - n1) * (n0 - n2)) — n0 the pairwise total, n1 the
+    reduced's tie pairs, n2 the reference's; accept_measure REUSED directly at
+    the strict-reference case (n2 = 0 — the flattened reference the latent
+    order, acceptance.py:158-198's own surface, never re-implemented); the
+    reference TIED (n2 > 0): the both-sides extension at accept_measure's own
+    counting grammar (co-membership and group order, the groups alone) — pairs
+    tied on EITHER side never scored, the reference's tie groups read AS GROUPS,
+    never flattened by an id-order tie-break; the realized case returned as a
+    datum (strict or tied) — the verdict never computed here.
+    Refuses when: the measure's definedness breaks — a side's tie pairs
+    exhausting the pair universe (the radical's floor) — the honest raise.
+    Re-run: deterministic — the same groups, the same counts.
+    Touches: nothing — pure over its arguments.
+    Provenance: quality-bar.md §1 (the general form ruled), re-measure.md §1(4),
+    acceptance.py:158-198 + :92-93.
+    """
+    members = tuple(item_id for group in reference for item_id in group)
+    n0 = len(members) * (len(members) - 1) // 2
+    n1 = _tie_pairs(reduced)
+    n2 = _tie_pairs(reference)
+    reference_strict = n2 == 0
+    if reference_strict:
+        concordant, discordant, tied = accept_measure(reduced, members)
+    else:
+        reduced_index = {item_id: index for index, group in enumerate(reduced) for item_id in group}
+        reference_index = {item_id: index for index, group in enumerate(reference) for item_id in group}
+        concordant = 0
+        discordant = 0
+        tied = 0
+        for i, item_a in enumerate(members):
+            for item_b in members[i + 1 :]:
+                same_reduced = reduced_index[item_a] == reduced_index[item_b]
+                same_reference = reference_index[item_a] == reference_index[item_b]
+                if same_reduced or same_reference:
+                    tied += 1
+                    continue
+                order_agrees = (reduced_index[item_a] < reduced_index[item_b]) == (
+                    reference_index[item_a] < reference_index[item_b]
+                )
+                if order_agrees:
+                    concordant += 1
+                else:
+                    discordant += 1
+    floor_product = (n0 - n1) * (n0 - n2)
+    if floor_product < 1:
+        raise ValueError("a side's tie pairs exhaust the pair universe — the degenerate emission, the honest raise")
+    tau_b = (concordant - discordant) / math.sqrt(floor_product)
+    return tau_b, concordant, discordant, tied, n1, n2, reference_strict
+
+
+def test_replay_run0008_reduced_vs_full() -> None:
+    """Fire the replay flight — both wholes emitted, the tau-b measured, the datum printed.
+
+    The mechanical asserted ONLY (the tau-b a float in [-1, 1]; the count gate;
+    the derivation's universe inside the declared set; the counted/asked/sampled/
+    re-ask counts consistent) — the verdict NEVER pre-written: the measured
+    values printed, the reading left to the record.
+    """
+    lines = _load_lines()
+    assert len(lines) == 320, "the count gate: 1 manifest line + 319 vote lines"
+    session, run_id, manifest = _replay_chain(lines)
+    # (1) THE REFERENCE — the full-coverage tally over the whole re-cast store.
+    full = session.tally_rank(run_id)
+    assert full.coverage_form == "full-v1", "the reference: the full-coverage emission"
+    vote_log = session.read_vote_state(run_id).vote_log
+    assert len(vote_log) == 319, "the count gate: the census holds the 319 recorded judgments"
+    # (2) THE DERIVATION — the spine at the pinned seed + the pre-registered s.
+    manifest_ids = tuple(row.id for row in manifest.items)
+    seed = derive_seed(RUN_STEM)
+    policy = AskPolicy(kind="binary-insertion-spine", s=SAMPLE_COUNT, seed=seed, manifest_order=manifest_ids)
+    derived = derive(frozenset(manifest_ids), seed, policy, _derivation_log(vote_log))
+    assert len(derived.ask_order) <= ASK_CEILING, "the realized asks at the n=13 worst case (37)"
+    counted_pairs = {pair for pair, kind in derived.license_classes.items() if kind != "closure-licensed"}
+    declared = {(pair.item_a, pair.item_b) for pair in schedule_pairs(manifest_ids)}
+    assert counted_pairs <= declared, "the counted universe inside the declared pair set"
+    assert counted_pairs == set(derived.ask_order) | set(derived.sampled) | set(derived.re_asks), (
+        "the counted universe the asked + the sampled + the re-asks (the partition)"
+    )
+    assert not (set(derived.re_asks) & set(derived.ask_order)), "counted pairs never re-asked"
+    assert len(derived.sampled) <= SAMPLE_COUNT, "the draw at the pre-registered s"
+    # (3) THE REDUCED — the scoped counted universe at the tally's own policy branch.
+    scoped = [record for record in vote_log if (record.pair.item_a, record.pair.item_b) in counted_pairs]
+    reduced_manifest = dataclasses.replace(
+        manifest,
+        ask_policy={"kind": "binary-insertion-spine", "s": SAMPLE_COUNT, "seed": seed},
+    )
+    reduced = tally_votes(reduced_manifest, scoped)
+    assert reduced.coverage_form == "spine-sampled-v1", "the reduced: the spine-sampled emission"
+    # (4) THE TAU-B — between the two ranked wholes, the ties carried as groups.
+    tau_b, concordant, discordant, tied, n1, n2, reference_strict = _measure_tau_b(
+        reduced.ranked_groups,
+        full.ranked_groups,
+    )
+    n0 = len(manifest.items) * (len(manifest.items) - 1) // 2
+    assert isinstance(tau_b, float) and -1.0 <= tau_b <= 1.0, "the mechanical: tau-b in [-1, 1]"
+    assert concordant + discordant + tied == n0, "the mechanical: P + Q + T the pairwise total"
+    # (5) THE PRINT — the measurement's output whole, the verdict never pre-written.
+    print("REPLAY RUN-0008 — the measurement's output whole (the datum, never the verdict)")
+    print(f"count gate: {len(lines) - 1} vote lines, {len(manifest.items)} items, quorum {manifest.quorum}")
+    print(f"seed: {seed} (derive_seed({RUN_STEM!r}) — the file stem, the run's identity)")
+    print(f"full whole ({full.coverage_form}) ranked groups: {full.ranked_groups}")
+    print(f"reduced whole ({reduced.coverage_form}) ranked groups: {reduced.ranked_groups}")
+    print(f"tau-b (tied-reference general form): {tau_b!r}")
+    print(f"counts: P={concordant} Q={discordant} T={tied} n1={n1} n2={n2}")
+    case = "strict (accept_measure reused)" if reference_strict else "tied (the both-sides extension)"
+    print(f"the realized case: {case}")
+    spine_counts = f"asked={len(derived.ask_order)}, sampled={len(derived.sampled)}, re_asks={len(derived.re_asks)}"
+    universe_counts = f"counted_pairs={len(counted_pairs)}, split_cells={len(derived.split_cells)}"
+    print(f"budget riders: {spine_counts}, {universe_counts}, scoped_votes={len(scoped)} of {len(vote_log)}")
+```

## Reported by togo — 2026-11-30T21:32:49Z

PIECE R1 rev 3: the create header corrected — -0,0 to -1,0

```diff
--- /dev/null
+++ b/.plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/replay_run0008.py
@@ -1,0 +1,301 @@
+# Copyright (C) 2026 Mark Losey. All rights reserved.
+"""replay_run0008 — the re-measurement's instrument: the replay flight, pytest-runnable.
+
+The recorded instrument (re-measure.md §1's shape): fired BY PATH (pytest
+.junro/evidence/Q-decision-optimization/replay_run0008.py — an explicit pytest path
+collects past the python_files pattern), never a suite member (the make test floor
+discovers test_*.py under tests/ alone), reading the runtime home's live record
+(.prioritree/runs/RUN-0008.jsonl — gitignored, absent in a clone: the script's
+refusal the clone's honest face). THE FLIGHT'S SEQUENCE (keisan's §0 order of acts —
+the reference pinned FIRST, the reduced second, the tau-b between, never the
+reverse): the count gate (the file whole — 1 manifest line + the vote lines, every
+re-cast unacknowledged, a doubled line the loud datum never smoothed), the reference
+whole F (the run re-cast through the door's own load form — register_run + the
+in-order re-casts, the presented-to-canonical mapping firing identically — tally_rank
+fired fresh, coverage_form "full-v1"), the reduced whole R (the derivation at
+derive_seed("RUN-0008") over the spine's AskPolicy at the pre-registered s=10, the
+manifest's payload order; the scoped counted universe; tally_votes at the manifest
+carrying the ask_policy — the tally's own policy branch re-scoping the gate,
+coverage_form "spine-sampled-v1"), the tau-b at the tied-reference general form
+(quality-bar §1's ruling: tau_b = (P-Q)/sqrt((n0-n1)(n0-n2)), accept_measure REUSED at
+the strict-reference case, never re-implemented; the reference's tie groups read AS
+GROUPS, never flattened by an id-order tie-break), the print — the measured values,
+the datum NEVER the verdict.
+
+Purpose: replay RUN-0008's recorded judgments through the pilot's landed machinery —
+both ranked wholes emitted, the tau-b measured between them, the budget riders
+printed — the measurement's output whole.
+Refuses when: the run file is absent (the clone's honest raise) or malformed (the
+door's own refusals ride through); a doubled or re-sent line fails the
+unacknowledged gate (the count gate refuses, never smooths); the tau-b's definedness
+breaks (a side's tie pairs exhausting the pair universe).
+Re-run: seed-deterministic — the same run file yields the byte-identical prints (the
+clock stamps never read; the chain replay mint-identical at the pure surfaces).
+Touches: one read of the runtime home's run file + fresh in-memory stores — no store
+write, no file write, no subprocess.
+Provenance: the decision-optimization effort, packet synthesize/re-measure-patch; the
+brief reports/synthesize/re-measure.md §1; the design reports/design/quality-bar.md
+§0-§1; the pilot's landed derivation.py + tally.py; run_store.py's own load form.
+"""
+
+from __future__ import annotations
+
+import dataclasses
+import json
+import math
+from pathlib import Path
+
+from prioritree.acceptance import accept_measure
+from prioritree.derivation import AskPolicy, derive
+from prioritree.registry import OperatorDeclaration, Registry, RunManifest
+from prioritree.scheduler import Pair, derive_seed, schedule_pairs
+from prioritree.session import Session
+from prioritree.tally import tally_votes
+from prioritree.votes import VoteRecord
+
+RUN_STEM: str = "RUN-0008"
+SAMPLE_COUNT: int = 10
+ASK_CEILING: int = 37
+
+# The evidence home (.junro/evidence) sits five components below the repo root (.plans /
+# ideation / <store> / .junro / evidence) — the root its ancestor at depth 5; the run
+# file under the root's runtime home, resolved from this script's own location.
+EVIDENCE_HOME: Path = Path(__file__).resolve().parents[1]
+REPO_ROOT: Path = EVIDENCE_HOME.parents[4]
+RUN_FILE: Path = REPO_ROOT / ".prioritree" / "runs" / f"{RUN_STEM}.jsonl"
+
+
+def _load_lines() -> list[dict[str, object]]:
+    """Load the run file's JSONL lines whole — the count gate's own read.
+
+    Purpose: read the module's own resolved run file (the evidence home's
+    ancestor at depth 5 the repo root — the runtime home's live record),
+    json.loads every line into flat objects.
+    Refuses when: the run file is absent (the clone's honest raise, named) or a
+    line parses to a non-object (the malformed record's honest raise).
+    Re-run: deterministic — the same file, the same lines.
+    Touches: one read of the runtime home's run file.
+    Provenance: re-measure.md §1(0) (the count gate first); run_store.py's own
+    JSONL form, cited.
+    """
+    if not RUN_FILE.is_file():
+        raise FileNotFoundError(
+            f"the run file {RUN_FILE} is absent — the runtime home is gitignored, "
+            "never in a clone; fire this replay at the tree that owns the record"
+        )
+    lines: list[dict[str, object]] = []
+    for raw_line in RUN_FILE.read_text(encoding="utf-8").splitlines():
+        value = json.loads(raw_line)
+        if not isinstance(value, dict):
+            raise ValueError(f"a flat JSON object per line, found {type(value).__name__}")
+        lines.append(value)
+    return lines
+
+
+def _replay_chain(lines: list[dict[str, object]]) -> tuple[Session, str, RunManifest]:
+    """Replay the run through a fresh Session — the loader's own form, the manifest held.
+
+    Purpose: register the manifest's ground (the items in payload order, the
+    operator, the quorum) and re-cast every vote line in mint order — the pair
+    AS CITED, the winner AS SENT, the presentation token carried (the door's
+    presented-to-canonical mapping replays identically); every re-cast must be
+    unacknowledged (a doubled or re-sent line leaves the count short — the count
+    gate's law); the manifest returned whole (register_run's own read-back, the
+    public op — never a private store reach).
+    Refuses when: any re-cast acknowledges (the doubled/re-sent line named, the
+    datum never smoothed); the door's own refusals ride through by type (a
+    malformed record never enters the store).
+    Re-run: deterministic — the same lines, the same store state.
+    Touches: fresh in-memory stores only.
+    Provenance: run_store.py's own reconstruction (register_run + the in-order
+    re-casts); re-measure.md §1(1) — the reference pinned FIRST.
+    """
+    manifest_line = lines[0]
+    operator_object = manifest_line["operator"]
+    session = Session(Registry())
+    run_id, manifest, _count = session.register_run(
+        [(row[0], row[1]) for row in manifest_line["items"]],
+        operator=OperatorDeclaration(
+            id=operator_object["id"],
+            question=operator_object["question"],
+            verdicts=frozenset(operator_object["verdicts"]),
+        ),
+        quorum=manifest_line["quorum"],
+    )
+    votes_cast = 0
+    for line in lines[1:]:
+        _vote_id, _record, count, acknowledged = session.cast_vote(
+            run_id,
+            Pair(item_a=line["pair"][0], item_b=line["pair"][1]),
+            line["winner"],
+            comparator_id=line["comparator_id"],
+            comparator_class=line["comparator_class"],
+            notes=line["notes"],
+            supersedes=line["supersedes"],
+            presentation_order=line["presentation_order"],
+        )
+        if acknowledged:
+            raise ValueError(
+                f"a doubled or re-sent line acknowledged at {line['vote_id']} — the "
+                "count gate refuses, the datum never smoothed"
+            )
+        votes_cast = count
+    assert votes_cast == len(lines) - 1, "the store holds every vote line exactly once"
+    return session, run_id, manifest
+
+
+def _derivation_log(vote_log: tuple[VoteRecord, ...]) -> list[dict[str, object]]:
+    """Map the census onto the derivation's expected form — tally.py's own conversion.
+
+    Purpose: build the mapping records derive consumes (vote_id, run_id, the
+    canonical pair as a tuple, winner, the comparator stamps, supersedes) — the
+    session's own call form, cited never re-invented.
+    Refuses when: never — a pure mapping over the records.
+    Re-run: deterministic — the same records, the equal maps.
+    Touches: nothing.
+    Provenance: session.py:298-309 + tally.py:554-566 (the identical forms),
+    re-measure.md §1(2).
+    """
+    return [
+        {
+            "vote_id": record.vote_id,
+            "run_id": record.run_id,
+            "pair": (record.pair.item_a, record.pair.item_b),
+            "winner": record.winner,
+            "comparator_id": record.comparator_id,
+            "comparator_class": record.comparator_class,
+            "supersedes": record.supersedes,
+        }
+        for record in vote_log
+    ]
+
+
+def _tie_pairs(ranked_groups: tuple[tuple[str, ...], ...]) -> int:
+    """Count one side's tie pairs — the sum of C(group size, 2) over the groups.
+
+    Purpose: the tau-b general form's per-side tie terms (n1 the reduced's, n2
+    the reference's) — the groups alone read, never scores.
+    Refuses when: never — a pure sum.
+    Re-run: deterministic.
+    Touches: nothing.
+    Provenance: quality-bar.md §1 (the tied-reference general form's terms).
+    """
+    return sum(len(group) * (len(group) - 1) // 2 for group in ranked_groups)
+
+
+def _measure_tau_b(
+    reduced: tuple[tuple[str, ...], ...],
+    reference: tuple[tuple[str, ...], ...],
+) -> tuple[float, int, int, int, int, int, bool]:
+    """Measure the tau-b between two ranked wholes — the tied-reference general form.
+
+    Purpose: the integer counts and the tau-b at quality-bar §1's ruled form
+    tau_b = (P - Q) / sqrt((n0 - n1) * (n0 - n2)) — n0 the pairwise total, n1 the
+    reduced's tie pairs, n2 the reference's; accept_measure REUSED directly at
+    the strict-reference case (n2 = 0 — the flattened reference the latent
+    order, acceptance.py:158-198's own surface, never re-implemented); the
+    reference TIED (n2 > 0): the both-sides extension at accept_measure's own
+    counting grammar (co-membership and group order, the groups alone) — pairs
+    tied on EITHER side never scored, the reference's tie groups read AS GROUPS,
+    never flattened by an id-order tie-break; the realized case returned as a
+    datum (strict or tied) — the verdict never computed here.
+    Refuses when: the measure's definedness breaks — a side's tie pairs
+    exhausting the pair universe (the radical's floor) — the honest raise.
+    Re-run: deterministic — the same groups, the same counts.
+    Touches: nothing — pure over its arguments.
+    Provenance: quality-bar.md §1 (the general form ruled), re-measure.md §1(4),
+    acceptance.py:158-198 + :92-93.
+    """
+    members = tuple(item_id for group in reference for item_id in group)
+    n0 = len(members) * (len(members) - 1) // 2
+    n1 = _tie_pairs(reduced)
+    n2 = _tie_pairs(reference)
+    reference_strict = n2 == 0
+    if reference_strict:
+        concordant, discordant, tied = accept_measure(reduced, members)
+    else:
+        reduced_index = {item_id: index for index, group in enumerate(reduced) for item_id in group}
+        reference_index = {item_id: index for index, group in enumerate(reference) for item_id in group}
+        concordant = 0
+        discordant = 0
+        tied = 0
+        for i, item_a in enumerate(members):
+            for item_b in members[i + 1 :]:
+                same_reduced = reduced_index[item_a] == reduced_index[item_b]
+                same_reference = reference_index[item_a] == reference_index[item_b]
+                if same_reduced or same_reference:
+                    tied += 1
+                    continue
+                order_agrees = (reduced_index[item_a] < reduced_index[item_b]) == (
+                    reference_index[item_a] < reference_index[item_b]
+                )
+                if order_agrees:
+                    concordant += 1
+                else:
+                    discordant += 1
+    floor_product = (n0 - n1) * (n0 - n2)
+    if floor_product < 1:
+        raise ValueError("a side's tie pairs exhaust the pair universe — the degenerate emission, the honest raise")
+    tau_b = (concordant - discordant) / math.sqrt(floor_product)
+    return tau_b, concordant, discordant, tied, n1, n2, reference_strict
+
+
+def test_replay_run0008_reduced_vs_full() -> None:
+    """Fire the replay flight — both wholes emitted, the tau-b measured, the datum printed.
+
+    The mechanical asserted ONLY (the tau-b a float in [-1, 1]; the count gate;
+    the derivation's universe inside the declared set; the counted/asked/sampled/
+    re-ask counts consistent) — the verdict NEVER pre-written: the measured
+    values printed, the reading left to the record.
+    """
+    lines = _load_lines()
+    assert len(lines) == 320, "the count gate: 1 manifest line + 319 vote lines"
+    session, run_id, manifest = _replay_chain(lines)
+    # (1) THE REFERENCE — the full-coverage tally over the whole re-cast store.
+    full = session.tally_rank(run_id)
+    assert full.coverage_form == "full-v1", "the reference: the full-coverage emission"
+    vote_log = session.read_vote_state(run_id).vote_log
+    assert len(vote_log) == 319, "the count gate: the census holds the 319 recorded judgments"
+    # (2) THE DERIVATION — the spine at the pinned seed + the pre-registered s.
+    manifest_ids = tuple(row.id for row in manifest.items)
+    seed = derive_seed(RUN_STEM)
+    policy = AskPolicy(kind="binary-insertion-spine", s=SAMPLE_COUNT, seed=seed, manifest_order=manifest_ids)
+    derived = derive(frozenset(manifest_ids), seed, policy, _derivation_log(vote_log))
+    assert len(derived.ask_order) <= ASK_CEILING, "the realized asks at the n=13 worst case (37)"
+    counted_pairs = {pair for pair, kind in derived.license_classes.items() if kind != "closure-licensed"}
+    declared = {(pair.item_a, pair.item_b) for pair in schedule_pairs(manifest_ids)}
+    assert counted_pairs <= declared, "the counted universe inside the declared pair set"
+    assert counted_pairs == set(derived.ask_order) | set(derived.sampled) | set(derived.re_asks), (
+        "the counted universe the asked + the sampled + the re-asks (the partition)"
+    )
+    assert not (set(derived.re_asks) & set(derived.ask_order)), "counted pairs never re-asked"
+    assert len(derived.sampled) <= SAMPLE_COUNT, "the draw at the pre-registered s"
+    # (3) THE REDUCED — the scoped counted universe at the tally's own policy branch.
+    scoped = [record for record in vote_log if (record.pair.item_a, record.pair.item_b) in counted_pairs]
+    reduced_manifest = dataclasses.replace(
+        manifest,
+        ask_policy={"kind": "binary-insertion-spine", "s": SAMPLE_COUNT, "seed": seed},
+    )
+    reduced = tally_votes(reduced_manifest, scoped)
+    assert reduced.coverage_form == "spine-sampled-v1", "the reduced: the spine-sampled emission"
+    # (4) THE TAU-B — between the two ranked wholes, the ties carried as groups.
+    tau_b, concordant, discordant, tied, n1, n2, reference_strict = _measure_tau_b(
+        reduced.ranked_groups,
+        full.ranked_groups,
+    )
+    n0 = len(manifest.items) * (len(manifest.items) - 1) // 2
+    assert isinstance(tau_b, float) and -1.0 <= tau_b <= 1.0, "the mechanical: tau-b in [-1, 1]"
+    assert concordant + discordant + tied == n0, "the mechanical: P + Q + T the pairwise total"
+    # (5) THE PRINT — the measurement's output whole, the verdict never pre-written.
+    print("REPLAY RUN-0008 — the measurement's output whole (the datum, never the verdict)")
+    print(f"count gate: {len(lines) - 1} vote lines, {len(manifest.items)} items, quorum {manifest.quorum}")
+    print(f"seed: {seed} (derive_seed({RUN_STEM!r}) — the file stem, the run's identity)")
+    print(f"full whole ({full.coverage_form}) ranked groups: {full.ranked_groups}")
+    print(f"reduced whole ({reduced.coverage_form}) ranked groups: {reduced.ranked_groups}")
+    print(f"tau-b (tied-reference general form): {tau_b!r}")
+    print(f"counts: P={concordant} Q={discordant} T={tied} n1={n1} n2={n2}")
+    case = "strict (accept_measure reused)" if reference_strict else "tied (the both-sides extension)"
+    print(f"the realized case: {case}")
+    spine_counts = f"asked={len(derived.ask_order)}, sampled={len(derived.sampled)}, re_asks={len(derived.re_asks)}"
+    universe_counts = f"counted_pairs={len(counted_pairs)}, split_cells={len(derived.split_cells)}"
+    print(f"budget riders: {spine_counts}, {universe_counts}, scoped_votes={len(scoped)} of {len(vote_log)}")
+```

## Reported by togo — 2026-11-30T21:46:20Z

PIECE R2 [RE-MEASURE]: the mechanism arc 1 — the synthetic replay's machinery, tau-b 1.0 at the consistent log

```diff
--- /dev/null
+++ b/tests/test_re_measure.py
@@ -1,0 +1,85 @@
+# Copyright (C) 2026 Mark Losey. All rights reserved.
+"""The re-measure unit's mechanism arc — the synthetic replay's machinery, clone-safe.
+
+Purpose: the replay's machinery proven end-to-end at a synthetic n=5 chain — the
+consistent log's full and reduced ranked wholes concordant at tau-b 1.0
+(accept_measure REUSED, never re-implemented), the derivation's reduction priced
+against C(5,2)=10, the spine's ask count the n=5 pin (7 — the alphabetical
+truth, every probe's lex-earlier item the winner, the searches 1+2+2+2).
+Refuses when: N/A — a test module.
+Re-run: pytest tests/test_re_measure.py.
+Touches: nothing — fresh in-memory stores alone, never the runtime home.
+Provenance: the decision-optimization effort, packet synthesize/re-measure-patch;
+the brief reports/synthesize/re-measure.md §2 (the arc's construction).
+"""
+
+from itertools import combinations
+
+from prioritree.acceptance import accept_measure
+from prioritree.derivation import AskPolicy, derive
+from prioritree.registry import OperatorDeclaration, Registry
+from prioritree.session import Session
+
+_IDS: tuple[str, ...] = ("a", "b", "c", "d", "e")
+_SEED: int = 7
+_SAMPLE_COUNT: int = 2
+
+
+def _cast_consistent(session: Session, run_id: str) -> None:
+    """Cast the consistent synthetic log — every pair's lex-earlier item wins, both classes per pair."""
+    for pair in combinations(_IDS, 2):
+        for comparator_class in ("human", "llm"):
+            session.cast_vote(run_id, pair, "prefer-a", comparator_id="synthetic", comparator_class=comparator_class)
+
+
+def test_synthetic_replay_machinery() -> None:
+    """The consistent log's full and reduced wholes — tau-b 1.0, the counted universe under C(5,2), the asks 7."""
+    operator = OperatorDeclaration(id="synthetic-op", question="Which comes first?")
+    items = [(item_id, f"label-{item_id}") for item_id in _IDS]
+    # (a) the full tally's ranked whole — the full universe, every pair voted at both classes
+    full_session = Session(Registry())
+    full_id, _manifest, _count = full_session.register_run(items, operator=operator)
+    _cast_consistent(full_session, full_id)
+    full = full_session.tally_rank(full_id)
+    assert full.coverage_form == "full-v1"
+    # (b) the derivation at the ids — a fixed seed, AskPolicy at s=2 → the reduced universe
+    reduced_session = Session(Registry())
+    reduced_id, _reduced_manifest, _reduced_count = reduced_session.register_run(
+        items,
+        operator=operator,
+        ask_policy={"kind": "binary-insertion-spine", "s": _SAMPLE_COUNT, "seed": _SEED},
+    )
+    _cast_consistent(reduced_session, reduced_id)
+    census = reduced_session.read_vote_state(reduced_id)
+    policy = AskPolicy(kind="binary-insertion-spine", s=_SAMPLE_COUNT, seed=_SEED, manifest_order=_IDS)
+    derived = derive(
+        frozenset(_IDS),
+        _SEED,
+        policy,
+        [
+            {
+                "vote_id": record.vote_id,
+                "run_id": record.run_id,
+                "pair": (record.pair.item_a, record.pair.item_b),
+                "winner": record.winner,
+                "comparator_id": record.comparator_id,
+                "comparator_class": record.comparator_class,
+                "supersedes": record.supersedes,
+            }
+            for record in census.vote_log
+        ],
+    )
+    # the n=5 pin: the alphabetical truth's spine asks 1+2+2+2 = 7, never the full 10
+    assert len(derived.ask_order) == 7
+    # (c) the reduced tally's ranked whole — the manifest carrying the ask_policy
+    reduced = reduced_session.tally_rank(reduced_id)
+    assert reduced.coverage_form == "spine-sampled-v1"
+    # (d) the assertions: the tau-b between the two wholes 1.0 (acceptance's own measure)
+    full_flat = tuple(item_id for group in full.ranked_groups for item_id in group)
+    concordant, discordant, _tied = accept_measure(reduced.ranked_groups, full_flat)
+    total_pairs = len(_IDS) * (len(_IDS) - 1) // 2
+    tau_b = (concordant - discordant) / total_pairs
+    assert tau_b == 1.0
+    # the reduction priced: the counted universe under C(5, 2) = 10
+    counted = sum(1 for kind in derived.license_classes.values() if kind != "closure-licensed")
+    assert counted < 10
+```

## Reported by togo — 2026-11-30T21:56:36Z

PIECE R3: the mechanism arc's ask-count re-truthed — 7 (the wrong extrapolation) to 6 (the end-placement pattern's true count)

```diff
--- a/tests/test_re_measure.py
+++ b/tests/test_re_measure.py
@@ -71,4 +71,5 @@
     )
-    # the n=5 pin: the alphabetical truth's spine asks 1+2+2+2 = 7, never the full 10
-    assert len(derived.ask_order) == 7
+    # the n=5 pin: the end-placement pattern — each new item lands at the chain's end,
+    # the probes the range's halvings — 1+1+2+2 = 6, never the full 10; the ceiling 8 at the middle placements
+    assert len(derived.ask_order) == 6
     # (c) the reduced tally's ranked whole — the manifest carrying the ask_policy
```

