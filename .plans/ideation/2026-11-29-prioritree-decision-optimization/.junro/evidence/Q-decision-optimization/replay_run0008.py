# Copyright (C) 2026 Mark Losey. All rights reserved.
"""replay_run0008 — the re-measurement's instrument: the replay flight, pytest-runnable.

The recorded instrument (re-measure.md §1's shape): fired BY PATH (pytest
.junro/evidence/Q-decision-optimization/replay_run0008.py — an explicit pytest path
collects past the python_files pattern), never a suite member (the make test floor
discovers test_*.py under tests/ alone), reading the runtime home's live record
(.prioritree/runs/RUN-0008.jsonl — gitignored, absent in a clone: the script's
refusal the clone's honest face). THE FLIGHT'S SEQUENCE (keisan's §0 order of acts —
the reference pinned FIRST, the reduced second, the tau-b between, never the
reverse): the count gate (the file whole — 1 manifest line + the vote lines, every
re-cast unacknowledged, a doubled line the loud datum never smoothed), the reference
whole F (the run re-cast through the door's own load form — register_run + the
in-order re-casts, the presented-to-canonical mapping firing identically — tally_rank
fired fresh, coverage_form "full-v1"), the reduced whole R (the derivation at
derive_seed("RUN-0008") over the spine's AskPolicy at the pre-registered s=10, the
manifest's payload order; the scoped counted universe; tally_votes at the manifest
carrying the ask_policy — the tally's own policy branch re-scoping the gate,
coverage_form "spine-sampled-v1"), the tau-b at the tied-reference general form
(quality-bar §1's ruling: tau_b = (P-Q)/sqrt((n0-n1)(n0-n2)), accept_measure REUSED at
the strict-reference case, never re-implemented; the reference's tie groups read AS
GROUPS, never flattened by an id-order tie-break), the print — the measured values,
the datum NEVER the verdict.

Purpose: replay RUN-0008's recorded judgments through the pilot's landed machinery —
both ranked wholes emitted, the tau-b measured between them, the budget riders
printed — the measurement's output whole.
Refuses when: the run file is absent (the clone's honest raise) or malformed (the
door's own refusals ride through); a doubled or re-sent line fails the
unacknowledged gate (the count gate refuses, never smooths); the tau-b's definedness
breaks (a side's tie pairs exhausting the pair universe).
Re-run: seed-deterministic — the same run file yields the byte-identical prints (the
clock stamps never read; the chain replay mint-identical at the pure surfaces).
Touches: one read of the runtime home's run file + fresh in-memory stores — no store
write, no file write, no subprocess.
Provenance: the decision-optimization effort, packet synthesize/re-measure-patch; the
brief reports/synthesize/re-measure.md §1; the design reports/design/quality-bar.md
§0-§1; the pilot's landed derivation.py + tally.py; run_store.py's own load form.
"""

from __future__ import annotations

import dataclasses
import json
import math
from pathlib import Path

from prioritree.acceptance import accept_measure
from prioritree.derivation import AskPolicy, derive
from prioritree.registry import OperatorDeclaration, Registry, RunManifest
from prioritree.scheduler import Pair, derive_seed, schedule_pairs
from prioritree.session import Session
from prioritree.tally import tally_votes
from prioritree.votes import VoteRecord

RUN_STEM: str = "RUN-0008"
SAMPLE_COUNT: int = 10
ASK_CEILING: int = 37

# The evidence home (.junro/evidence) sits five components below the repo root (.plans /
# ideation / <store> / .junro / evidence) — the root its ancestor at depth 5; the run
# file under the root's runtime home, resolved from this script's own location.
EVIDENCE_HOME: Path = Path(__file__).resolve().parents[1]
REPO_ROOT: Path = EVIDENCE_HOME.parents[4]
RUN_FILE: Path = REPO_ROOT / ".prioritree" / "runs" / f"{RUN_STEM}.jsonl"


def _load_lines() -> list[dict[str, object]]:
    """Load the run file's JSONL lines whole — the count gate's own read.

    Purpose: read the module's own resolved run file (the evidence home's
    ancestor at depth 5 the repo root — the runtime home's live record),
    json.loads every line into flat objects.
    Refuses when: the run file is absent (the clone's honest raise, named) or a
    line parses to a non-object (the malformed record's honest raise).
    Re-run: deterministic — the same file, the same lines.
    Touches: one read of the runtime home's run file.
    Provenance: re-measure.md §1(0) (the count gate first); run_store.py's own
    JSONL form, cited.
    """
    if not RUN_FILE.is_file():
        raise FileNotFoundError(
            f"the run file {RUN_FILE} is absent — the runtime home is gitignored, "
            "never in a clone; fire this replay at the tree that owns the record"
        )
    lines: list[dict[str, object]] = []
    for raw_line in RUN_FILE.read_text(encoding="utf-8").splitlines():
        value = json.loads(raw_line)
        if not isinstance(value, dict):
            raise ValueError(f"a flat JSON object per line, found {type(value).__name__}")
        lines.append(value)
    return lines


def _replay_chain(lines: list[dict[str, object]]) -> tuple[Session, str, RunManifest]:
    """Replay the run through a fresh Session — the loader's own form, the manifest held.

    Purpose: register the manifest's ground (the items in payload order, the
    operator, the quorum) and re-cast every vote line in mint order — the pair
    AS CITED, the winner AS SENT, the presentation token carried (the door's
    presented-to-canonical mapping replays identically); every re-cast must be
    unacknowledged (a doubled or re-sent line leaves the count short — the count
    gate's law); the manifest returned whole (register_run's own read-back, the
    public op — never a private store reach).
    Refuses when: any re-cast acknowledges (the doubled/re-sent line named, the
    datum never smoothed); the door's own refusals ride through by type (a
    malformed record never enters the store).
    Re-run: deterministic — the same lines, the same store state.
    Touches: fresh in-memory stores only.
    Provenance: run_store.py's own reconstruction (register_run + the in-order
    re-casts); re-measure.md §1(1) — the reference pinned FIRST.
    """
    manifest_line = lines[0]
    operator_object = manifest_line["operator"]
    session = Session(Registry())
    run_id, manifest, _count = session.register_run(
        [(row[0], row[1]) for row in manifest_line["items"]],
        operator=OperatorDeclaration(
            id=operator_object["id"],
            question=operator_object["question"],
            verdicts=frozenset(operator_object["verdicts"]),
        ),
        quorum=manifest_line["quorum"],
    )
    votes_cast = 0
    for line in lines[1:]:
        _vote_id, _record, count, acknowledged = session.cast_vote(
            run_id,
            Pair(item_a=line["pair"][0], item_b=line["pair"][1]),
            line["winner"],
            comparator_id=line["comparator_id"],
            comparator_class=line["comparator_class"],
            notes=line["notes"],
            supersedes=line["supersedes"],
            presentation_order=line["presentation_order"],
        )
        if acknowledged:
            raise ValueError(
                f"a doubled or re-sent line acknowledged at {line['vote_id']} — the "
                "count gate refuses, the datum never smoothed"
            )
        votes_cast = count
    assert votes_cast == len(lines) - 1, "the store holds every vote line exactly once"
    return session, run_id, manifest


def _derivation_log(vote_log: tuple[VoteRecord, ...]) -> list[dict[str, object]]:
    """Map the census onto the derivation's expected form — tally.py's own conversion.

    Purpose: build the mapping records derive consumes (vote_id, run_id, the
    canonical pair as a tuple, winner, the comparator stamps, supersedes) — the
    session's own call form, cited never re-invented.
    Refuses when: never — a pure mapping over the records.
    Re-run: deterministic — the same records, the equal maps.
    Touches: nothing.
    Provenance: session.py:298-309 + tally.py:554-566 (the identical forms),
    re-measure.md §1(2).
    """
    return [
        {
            "vote_id": record.vote_id,
            "run_id": record.run_id,
            "pair": (record.pair.item_a, record.pair.item_b),
            "winner": record.winner,
            "comparator_id": record.comparator_id,
            "comparator_class": record.comparator_class,
            "supersedes": record.supersedes,
        }
        for record in vote_log
    ]


def _tie_pairs(ranked_groups: tuple[tuple[str, ...], ...]) -> int:
    """Count one side's tie pairs — the sum of C(group size, 2) over the groups.

    Purpose: the tau-b general form's per-side tie terms (n1 the reduced's, n2
    the reference's) — the groups alone read, never scores.
    Refuses when: never — a pure sum.
    Re-run: deterministic.
    Touches: nothing.
    Provenance: quality-bar.md §1 (the tied-reference general form's terms).
    """
    return sum(len(group) * (len(group) - 1) // 2 for group in ranked_groups)


def _measure_tau_b(
    reduced: tuple[tuple[str, ...], ...],
    reference: tuple[tuple[str, ...], ...],
) -> tuple[float, int, int, int, int, int, bool]:
    """Measure the tau-b between two ranked wholes — the tied-reference general form.

    Purpose: the integer counts and the tau-b at quality-bar §1's ruled form
    tau_b = (P - Q) / sqrt((n0 - n1) * (n0 - n2)) — n0 the pairwise total, n1 the
    reduced's tie pairs, n2 the reference's; accept_measure REUSED directly at
    the strict-reference case (n2 = 0 — the flattened reference the latent
    order, acceptance.py:158-198's own surface, never re-implemented); the
    reference TIED (n2 > 0): the both-sides extension at accept_measure's own
    counting grammar (co-membership and group order, the groups alone) — pairs
    tied on EITHER side never scored, the reference's tie groups read AS GROUPS,
    never flattened by an id-order tie-break; the realized case returned as a
    datum (strict or tied) — the verdict never computed here.
    Refuses when: the measure's definedness breaks — a side's tie pairs
    exhausting the pair universe (the radical's floor) — the honest raise.
    Re-run: deterministic — the same groups, the same counts.
    Touches: nothing — pure over its arguments.
    Provenance: quality-bar.md §1 (the general form ruled), re-measure.md §1(4),
    acceptance.py:158-198 + :92-93.
    """
    members = tuple(item_id for group in reference for item_id in group)
    n0 = len(members) * (len(members) - 1) // 2
    n1 = _tie_pairs(reduced)
    n2 = _tie_pairs(reference)
    reference_strict = n2 == 0
    if reference_strict:
        concordant, discordant, tied = accept_measure(reduced, members)
    else:
        reduced_index = {item_id: index for index, group in enumerate(reduced) for item_id in group}
        reference_index = {item_id: index for index, group in enumerate(reference) for item_id in group}
        concordant = 0
        discordant = 0
        tied = 0
        for i, item_a in enumerate(members):
            for item_b in members[i + 1 :]:
                same_reduced = reduced_index[item_a] == reduced_index[item_b]
                same_reference = reference_index[item_a] == reference_index[item_b]
                if same_reduced or same_reference:
                    tied += 1
                    continue
                order_agrees = (reduced_index[item_a] < reduced_index[item_b]) == (
                    reference_index[item_a] < reference_index[item_b]
                )
                if order_agrees:
                    concordant += 1
                else:
                    discordant += 1
    floor_product = (n0 - n1) * (n0 - n2)
    if floor_product < 1:
        raise ValueError("a side's tie pairs exhaust the pair universe — the degenerate emission, the honest raise")
    tau_b = (concordant - discordant) / math.sqrt(floor_product)
    return tau_b, concordant, discordant, tied, n1, n2, reference_strict


def test_replay_run0008_reduced_vs_full() -> None:
    """Fire the replay flight — both wholes emitted, the tau-b measured, the datum printed.

    The mechanical asserted ONLY (the tau-b a float in [-1, 1]; the count gate;
    the derivation's universe inside the declared set; the counted/asked/sampled/
    re-ask counts consistent) — the verdict NEVER pre-written: the measured
    values printed, the reading left to the record.
    """
    lines = _load_lines()
    assert len(lines) == 320, "the count gate: 1 manifest line + 319 vote lines"
    session, run_id, manifest = _replay_chain(lines)
    # (1) THE REFERENCE — the full-coverage tally over the whole re-cast store.
    full = session.tally_rank(run_id)
    assert full.coverage_form == "full-v1", "the reference: the full-coverage emission"
    vote_log = session.read_vote_state(run_id).vote_log
    assert len(vote_log) == 319, "the count gate: the census holds the 319 recorded judgments"
    # (2) THE DERIVATION — the spine at the pinned seed + the pre-registered s.
    manifest_ids = tuple(row.id for row in manifest.items)
    seed = derive_seed(RUN_STEM)
    policy = AskPolicy(kind="binary-insertion-spine", s=SAMPLE_COUNT, seed=seed, manifest_order=manifest_ids)
    derived = derive(frozenset(manifest_ids), seed, policy, _derivation_log(vote_log))
    assert len(derived.ask_order) <= ASK_CEILING, "the realized asks at the n=13 worst case (37)"
    counted_pairs = {pair for pair, kind in derived.license_classes.items() if kind != "closure-licensed"}
    declared = {(pair.item_a, pair.item_b) for pair in schedule_pairs(manifest_ids)}
    assert counted_pairs <= declared, "the counted universe inside the declared pair set"
    assert counted_pairs == set(derived.ask_order) | set(derived.sampled) | set(derived.re_asks), (
        "the counted universe the asked + the sampled + the re-asks (the partition)"
    )
    assert not (set(derived.re_asks) & set(derived.ask_order)), "counted pairs never re-asked"
    assert len(derived.sampled) <= SAMPLE_COUNT, "the draw at the pre-registered s"
    # (3) THE REDUCED — the scoped counted universe at the tally's own policy branch.
    scoped = [record for record in vote_log if (record.pair.item_a, record.pair.item_b) in counted_pairs]
    reduced_manifest = dataclasses.replace(
        manifest,
        ask_policy={"kind": "binary-insertion-spine", "s": SAMPLE_COUNT, "seed": seed},
    )
    reduced = tally_votes(reduced_manifest, scoped)
    assert reduced.coverage_form == "spine-sampled-v1", "the reduced: the spine-sampled emission"
    # (4) THE TAU-B — between the two ranked wholes, the ties carried as groups.
    tau_b, concordant, discordant, tied, n1, n2, reference_strict = _measure_tau_b(
        reduced.ranked_groups,
        full.ranked_groups,
    )
    n0 = len(manifest.items) * (len(manifest.items) - 1) // 2
    assert isinstance(tau_b, float) and -1.0 <= tau_b <= 1.0, "the mechanical: tau-b in [-1, 1]"
    assert concordant + discordant + tied == n0, "the mechanical: P + Q + T the pairwise total"
    # (5) THE PRINT — the measurement's output whole, the verdict never pre-written.
    print("REPLAY RUN-0008 — the measurement's output whole (the datum, never the verdict)")
    print(f"count gate: {len(lines) - 1} vote lines, {len(manifest.items)} items, quorum {manifest.quorum}")
    print(f"seed: {seed} (derive_seed({RUN_STEM!r}) — the file stem, the run's identity)")
    print(f"full whole ({full.coverage_form}) ranked groups: {full.ranked_groups}")
    print(f"reduced whole ({reduced.coverage_form}) ranked groups: {reduced.ranked_groups}")
    print(f"tau-b (tied-reference general form): {tau_b!r}")
    print(f"counts: P={concordant} Q={discordant} T={tied} n1={n1} n2={n2}")
    case = "strict (accept_measure reused)" if reference_strict else "tied (the both-sides extension)"
    print(f"the realized case: {case}")
    spine_counts = f"asked={len(derived.ask_order)}, sampled={len(derived.sampled)}, re_asks={len(derived.re_asks)}"
    universe_counts = f"counted_pairs={len(counted_pairs)}, split_cells={len(derived.split_cells)}"
    print(f"budget riders: {spine_counts}, {universe_counts}, scoped_votes={len(scoped)} of {len(vote_log)}")
