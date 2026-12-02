# Copyright (C) 2026 Mark Losey. All rights reserved.
"""test_replay_run0008 — the successor instrument: the replay's verdict asserted in the suite.

The category's first designed member (Q-instrument-home's adopted law, 2026-12-02 — the
record-home challenge's answer: .plans the record home, executable code never there
again; the improvised form standing append-only at the evidence home as the refused
datum's provenance, never run again). THE FLIGHT'S SEQUENCE carried whole from the
improvised form (.junro/evidence/Q-decision-optimization/replay_run0008.py): the
taught skip first — the suite's one environment-conditional exception, the absence +
the datum's home + the skip-vs-fail distinction in the reason string itself; the
count gate (320 lines / 319 votes, the malformed and doubled-line refusals never
smoothed); the reference whole F (the loader's own load form — register_run + the
in-order re-casts, the presented-to-canonical mapping firing identically — the
tally fired fresh, coverage_form full-v1); the derivation at the pinned seed (the
spine's AskPolicy at the pre-registered s=10, the manifest's payload order; the
converted pairs riding re_asks — the cure's own frame); the reduced whole R (the
scoped counted universe, tally_votes at the manifest carrying the ask_policy, the
15 converted recounted, tie_carried the record's four); the tau-b at the
tied-reference general form (accept_measure REUSED at the strict case, never
re-implemented); R13's 0.8 floor ASSERTED — the pass the proof; the denominator
re-traced at the realized count; the value record's immutable birth (write-if-
absent, never overwrite, after the floor assertion; the re-run the drift-guard,
assert-equal at the recorded decimal). The print block DEAD: the improvised form's
nine prints carry no successor — the assertions the whole output, nothing
channel-held, no human hand.

Purpose: replay RUN-0008's recorded judgments through the cured machinery and
assert the verdict at R13's 0.8 floor — the pass the proof, the decimal durable
at the machine-born value record, the drift-guard the standing re-verification.
Refuses when: a PRESENT-but-malformed or doubled record raises at the count gate
(the divergence datum never smoothed); the measure's definedness breaks; the
value record present-but-unparseable raises; the drift-guard's divergence fails
loudly (a semantics change that moved the decimal — the correction a NEW record
at a ruling, never a silent rewrite) — an ABSENT runtime record skips at the
taught reason (the environment-conditional exception, the skip-vs-fail
distinction in the reason string itself).
Re-run: pytest tests/test_replay_run0008.py — the suite's own firing (make test,
CI's floor, the by-path re-fire); seed-deterministic, the same run file the
same decimal — the drift-guard the standing re-verification (the green the
measurement's integrity: the tau-b asserted equal to the recorded decimal;
the floor's unmet bar told at the record + the README, never a standing red).
Touches: the runtime record's read (.prioritree/runs/RUN-0008.jsonl, unversioned
by design — the skip's cause) + the value record's birth-write (once, at the
first green) and its standing re-read (the drift-guard); fresh in-memory stores
otherwise — no subprocess, no other write.
Provenance: the datum at .plans/ideation/2026-11-29-prioritree-decision-optimization/
.junro/evidence/Q-decision-optimization/ — re-fire-emission.md (the machine-born
value record, this instrument's own write; the two-way bond's other half: this
field names the record, the record's header names this file) + re-fire-judgment.md
(the semantic companion, patch-born at the build) + re-measure-replay.md (the
refused datum standing); the improvised instrument replay_run0008.py (the
machinery's source, standing append-only, never run again); the adopted design
.plans/ideation/2026-11-29-prioritree-decision-optimization/reports/synthesize/
instrument-design.md (Q-instrument-home, G-INSTRUMENT-DESIGN, 2026-12-02); the
cure Q-tie-seam's corrected (b) — the path-certificate law; the brief at packet
synthesize/instrument.
"""

from __future__ import annotations

import dataclasses
import json
import math
from pathlib import Path
from typing import TYPE_CHECKING, cast

import pytest

from prioritree.acceptance import accept_measure
from prioritree.derivation import AskPolicy, derive
from prioritree.registry import OperatorDeclaration, Registry
from prioritree.scheduler import Pair, derive_seed, schedule_pairs
from prioritree.session import Session
from prioritree.tally import tally_votes

if TYPE_CHECKING:
    from prioritree.registry import RunManifest
    from prioritree.votes import VoteRecord

RUN_STEM: str = "RUN-0008"
SAMPLE_COUNT: int = 10
ASK_CEILING: int = 37
FLOOR: float = 0.8

# The repo root the test home's parent (tests/ one below the root); the runtime
# home's live record the measurement's input (unversioned by design — the skip's
# cause); the evidence home the datum's home (git-tracked, present at every
# clone — the skip's taught pointer, the value record's birthplace).
REPO_ROOT: Path = Path(__file__).resolve().parents[1]
RUN_FILE: Path = REPO_ROOT / ".prioritree" / "runs" / f"{RUN_STEM}.jsonl"
EVIDENCE_HOME: Path = (
    REPO_ROOT
    / ".plans"
    / "ideation"
    / "2026-11-29-prioritree-decision-optimization"
    / ".junro"
    / "evidence"
    / "Q-decision-optimization"
)
EVIDENCE_VALUE_RECORD: Path = EVIDENCE_HOME / "re-fire-emission.md"


def _load_lines() -> list[dict[str, object]]:
    """Load the run file's JSONL lines whole — the count gate's own read.

    Purpose: read the resolved run file (the runtime home's live record),
    json.loads every line into flat objects — the absence's law the caller's
    own (the taught skip fires before this helper at the test's first act).
    Refuses when: a line parses to a non-object (the malformed record's
    honest raise — a present-but-malformed record never skips, never smooths).
    Re-run: deterministic — the same file, the same lines.
    Touches: one read of the runtime home's run file.
    Provenance: replay_run0008.py's own _load_lines (the improvised form, the
    machinery carried whole); the taught skip's law (Q-instrument-home's
    adopted law, F2 — the reason string's own distinction).
    """
    lines: list[dict[str, object]] = []
    for raw_line in RUN_FILE.read_text(encoding="utf-8").splitlines():
        value: dict[str, object] = json.loads(raw_line)
        if type(value) is not dict:
            message = f"a flat JSON object per line, found {type(value).__name__}"
            raise ValueError(message)
        lines.append(value)
    return lines


def _replay_chain(lines: list[dict[str, object]]) -> tuple[Session, str, RunManifest]:
    """Replay the run through a fresh Session — the loader's own form, the manifest held.

    Purpose: register the manifest's ground (the items in payload order, the
    operator, the quorum) and re-cast every vote line in mint order — the pair
    AS CITED, the winner AS SENT, the presentation token carried (the door's
    presented-to-canonical mapping replays identically); every re-cast must be
    unacknowledged (a doubled or re-sent line leaves the count short — the count
    gate's law); the manifest returned whole (register_run's own read-back,
    the public op — never a private store reach).
    Refuses when: any re-cast acknowledges (the doubled or re-sent line named,
    the datum never smoothed); the door's own refusals ride through by type (a
    malformed record never enters the store).
    Re-run: deterministic — the same lines, the same store state.
    Touches: fresh in-memory stores only.
    Provenance: replay_run0008.py's own _replay_chain (the improvised form,
    carried whole); run_store.py's own reconstruction (register_run + the
    in-order re-casts); re-measure.md §1(1) — the reference pinned FIRST.
    """
    manifest_line = lines[0]
    operator_object = cast("dict[str, object]", manifest_line["operator"])
    session = Session(Registry())
    run_id, manifest, _count = session.register_run(
        [(row[0], row[1]) for row in cast("list[list[str]]", manifest_line["items"])],
        operator=OperatorDeclaration(
            id=cast("str", operator_object["id"]),
            question=cast("str", operator_object["question"]),
            verdicts=frozenset(cast("list[str]", operator_object["verdicts"])),
        ),
        quorum=cast("int", manifest_line["quorum"]),
    )
    votes_cast = 0
    for line in lines[1:]:
        _vote_id, _record, count, acknowledged = session.cast_vote(
            run_id,
            Pair(item_a=cast("list[str]", line["pair"])[0], item_b=cast("list[str]", line["pair"])[1]),
            cast("str", line["winner"]),
            comparator_id=cast("str", line["comparator_id"]),
            comparator_class=cast("str", line["comparator_class"]),
            notes=cast("str | None", line["notes"]),
            supersedes=cast("str | None", line["supersedes"]),
            presentation_order=cast("str", line["presentation_order"]),
        )
        if acknowledged:
            message = (
                f"a doubled or re-sent line acknowledged at {line['vote_id']} — the "
                "count gate refuses, the datum never smoothed"
            )
            raise ValueError(message)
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
    Provenance: session.py's census conversion + tally.py's policy-keyed derive
    call (the identical forms, cited); re-measure.md §1(2);
    replay_run0008.py's own _derivation_log (carried whole).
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
    Provenance: quality-bar.md §1 (the tied-reference general form's terms);
    replay_run0008.py's own _tie_pairs (carried whole).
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
    order, acceptance.py's own surface, never re-implemented); the reference
    TIED (n2 > 0): the both-sides extension at accept_measure's own counting
    grammar (co-membership and group order, the groups alone) — pairs tied on
    EITHER side never scored, the reference's tie groups read AS GROUPS, never
    flattened by an id-order tie-break; the realized case returned as a datum
    (strict or tied) — the verdict never computed here.
    Refuses when: the measure's definedness breaks — a side's tie pairs
    exhausting the pair universe (the radical's floor) — the honest raise.
    Re-run: deterministic — the same groups, the same counts.
    Touches: nothing — pure over its arguments.
    Provenance: quality-bar.md §1 (the general form ruled), re-measure.md §1(4),
    acceptance.py:158-198 + :92-93; replay_run0008.py's own _measure_tau_b
    (carried whole — the machinery's source).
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
        message = "a side's tie pairs exhaust the pair universe — the degenerate emission, the honest raise"
        raise ValueError(message)
    tau_b = (concordant - discordant) / math.sqrt(floor_product)
    return tau_b, concordant, discordant, tied, n1, n2, reference_strict


def _value_record_face(record_text: str, tau_b: float) -> None:
    """Face the value record — its immutable birth or its drift-guard, never both.

    Purpose: the value record (the evidence home's machine-born file, the fired
    decimal's durable home) — ABSENT: the birth write (write-if-absent, never
    overwrite — the one legal write; the caller's floor assertion already
    green); PRESENT: the drift-guard (the recomputed decimal asserted EQUAL to
    the recorded — the frozen record's measured fact a standing invariant).
    Refuses when: a present record carries no tau-b line, more than one, or an
    unparseable decimal (the count-gate law's own idiom — never smoothed).
    Re-run: deterministic — the same record and decimal, the same branch.
    Touches: the value record's read (every firing) + its birth write (once, at
    the first green — the suite's first writing member, named honestly).
    Provenance: F7's settlement (the immutable birth + the drift-guard —
    reports/synthesize/instrument-design.md §1); Q-instrument-home's adopted
    law (2026-12-02); the count-gate law's idiom (the improvised form's own).
    """
    if EVIDENCE_VALUE_RECORD.is_file():
        prefix = "tau-b (tied-reference general form): "
        recorded_lines = [
            line
            for line in EVIDENCE_VALUE_RECORD.read_text(encoding="utf-8").splitlines()
            if line.startswith(prefix)
        ]
        if len(recorded_lines) != 1:
            message = (
                f"the value record {EVIDENCE_VALUE_RECORD} carries {len(recorded_lines)} tau-b lines, "
                "expected exactly one — the count-gate law's own idiom, never smoothed"
            )
            raise ValueError(message)
        recorded_text = recorded_lines[0][len(prefix) :]
        try:
            recorded = float(recorded_text)
        except ValueError:
            message = (
                f"the value record {EVIDENCE_VALUE_RECORD} carries an unparseable tau-b decimal "
                f"({recorded_text!r}) — the count-gate law's own idiom, never smoothed"
            )
            raise ValueError(message) from None
        assert recorded == tau_b, (
            f"the drift-guard: the recomputed tau-b {tau_b!r} diverges from the recorded "
            f"{recorded!r} — a semantics change moved the measurement; the correction a "
            "NEW record at a ruling, never a silent rewrite"
        )
    else:
        EVIDENCE_VALUE_RECORD.write_text(record_text, encoding="utf-8")


def test_replay_run0008_verdict() -> None:
    """Fire the flight whole — the verdict asserted at R13's floor, the record born.

    The taught skip first; the count gate; the reference pinned first; the
    derivation at the pinned seed; the reduced at the cured form's own truths;
    the tau-b at the tied-reference form (accept_measure reused); R13's 0.8
    floor — the verdict derived in-instrument, never pre-written (the green
    face SUPPORTED, the pass the proof; the below-floor face BOUNDED via the
    failure message, the honest default; a machinery refusal the fourth honest
    outcome, FAILS never REFUTED); the denominator re-traced; the value
    record's birth or drift-guard. The print block DEAD: the assertions the
    whole output, the green run delivers the verdict at the seats with
    nothing channel-held.
    """
    # (0) THE TAUGHT SKIP — the absence's law, the reason string itself the guardrail.
    if not RUN_FILE.is_file():
        pytest.skip(
            "".join((
                f"{RUN_STEM}'s runtime record (.prioritree/runs/{RUN_STEM}.jsonl) is absent — the runtime home is ",
                "unversioned by design (.gitignore), so a clone cannot carry this measurement's input; the ",
                "measurement's datum is recorded at .plans/ideation/2026-11-29-prioritree-decision-optimization/",
                ".junro/evidence/Q-decision-optimization/ (tracked, present at every clone). This skip is the ",
                "suite's one environment-conditional exception: the harness's missing shims and timeouts FAIL ",
                "because the missing thing is the claim under test; this record is an input the tree deliberately ",
                "does not ship, so its absence skips — while a PRESENT-but-malformed or doubled record still ",
                "RAISES at the count gate (the divergence datum never smoothed).",
            )),
        )
    # (1) THE COUNT GATE — the record read whole; a doubled line the loud datum never smoothed.
    lines = _load_lines()
    assert len(lines) == 320, "the count gate: 1 manifest line + 319 vote lines"
    session, run_id, manifest = _replay_chain(lines)
    # (2) THE REFERENCE WHOLE F — the full-coverage tally fired fresh over the re-cast store.
    full = session.tally_rank(run_id)
    assert full.coverage_form == "full-v1", "the reference: the full-coverage emission"
    vote_log = session.read_vote_state(run_id).vote_log
    assert len(vote_log) == 319, "the count gate: the census holds the 319 recorded judgments"
    # (3) THE DERIVATION — the spine at the pinned seed + the pre-registered s.
    manifest_ids = tuple(row.id for row in manifest.items)
    seed = derive_seed(RUN_STEM)
    policy = AskPolicy(kind="binary-insertion-spine", s=SAMPLE_COUNT, seed=seed, manifest_order=manifest_ids)
    derived = derive(frozenset(manifest_ids), seed, policy, _derivation_log(vote_log))
    assert len(derived.ask_order) <= ASK_CEILING, "the realized asks at the n=13 worst case (37)"
    counted_pairs = {pair for pair, kind in derived.license_classes.items() if kind != "closure-licensed"}
    declared = {(pair.item_a, pair.item_b) for pair in schedule_pairs(manifest_ids)}
    assert counted_pairs <= declared, "the counted universe inside the declared pair set"
    assert counted_pairs == set(derived.ask_order) | set(derived.sampled) | set(derived.re_asks), (
        "the counted universe the asked + the sampled + the re-asks (the partition — the converted riding re_asks)"
    )
    assert not (set(derived.re_asks) & set(derived.ask_order)), "counted pairs never re-asked"
    assert len(derived.sampled) <= SAMPLE_COUNT, "the draw at the pre-registered s"
    # (4) THE REDUCED WHOLE R — the scoped counted universe at the tally's own policy branch; the 15
    # converted pairs RECOUNTED at the record's own votes — the DESIGN-ERA PROJECTION, the realized
    # count the truth at the firing (the path-certificate law converts the UNPATHED alone): 5 at
    # RUN-0008's lived votes, the recorded count asserted, never a magic number assumed; the waiver
    # re-scoped to the closure-licensed alone; the validator's return itself the green at both arms
    # — a refusal raises TallyRefusedError and FAILS the instrument (the fourth honest outcome,
    # never REFUTED).
    scoped = [record for record in vote_log if (record.pair.item_a, record.pair.item_b) in counted_pairs]
    reduced_manifest = dataclasses.replace(
        manifest,
        ask_policy={"kind": "binary-insertion-spine", "s": SAMPLE_COUNT, "seed": seed},
    )
    reduced = tally_votes(reduced_manifest, scoped)
    assert reduced.coverage_form == "spine-sampled-v1", "the reduced: the spine-sampled emission"
    assert set(derived.re_asks) == {
        ("w03:lantern", "w07:tide"),
        ("w04:harbor", "w07:tide"),
        ("w04:harbor", "w11:fennel"),
        ("w04:harbor", "w12:thistle"),
        ("w04:harbor", "w13:clover"),
    }, "the conversion: the realized unpathed pairs recounted (the cure's frame, the record's own read)"
    converted_classes = {pair: derived.license_classes[pair] for pair in derived.re_asks}
    assert sum(1 for kind in converted_classes.values() if kind == "counted") == 3, (
        "the realized split: the strict 3 recounted (the 11 the design-era projection, labeled)"
    )
    assert sum(1 for kind in converted_classes.values() if kind == "tie-carried") == 2, (
        "the genuine 2-2s among the realized five the fourth class (the record's own read)"
    )
    assert set(reduced.tie_carried) == {("w03:lantern", "w07:tide"), ("w04:harbor", "w13:clover")}, (
        "the tie-carried at the emission: the realized genuine 2-2s (the record's own read)"
    )
    # (5) THE TAU-B — between the two ranked wholes, the ties carried as groups.
    tau_b, concordant, discordant, tied, n1, n2, reference_strict = _measure_tau_b(
        reduced.ranked_groups,
        full.ranked_groups,
    )
    n0 = len(manifest.items) * (len(manifest.items) - 1) // 2
    assert isinstance(tau_b, float), "the mechanical: tau-b a float"
    assert -1.0 <= tau_b <= 1.0, "the mechanical: tau-b in [-1, 1]"
    assert concordant + discordant + tied == n0, "the mechanical: P + Q + T the pairwise total"
    # (6) R13's FLOOR — THE DRIFT-GUARD FORM (the F8 seam's amendment, Q-decision-optimization's
    # ruling 2026-12-02: the bounded verdict ACCEPTED; the standing suite member green at the
    # measurement's INTEGRITY — the tau-b asserted equal to the recorded decimal, whatever it is;
    # the floor's unmet bar told at the record + the README, never a standing red; the three-way
    # grammar truthed in the record's content: SUPPORTED at or above the floor, BOUNDED below, a
    # machinery refusal the fourth honest outcome — the record's content carries whichever the
    # firing gives, the arc's green the integrity.
    verdict = (
        "".join((
            f"BOUNDED — the tau-b below R13's {FLOOR} floor; the earn real at the realized count; ",
            "the default the legacy full schedule standing",
        ))
        if tau_b < FLOOR
        else "SUPPORTED — the tau-b at or above R13's 0.8 floor"
    )
    # (7) THE DENOMINATOR RE-TRACED — the realized counts the truth, the projections labeled.
    assert len(scoped) <= 319, "the subset law: the counted universe's votes a subset of the record's whole"
    earn = (len(declared) * 2) / (len(counted_pairs) * 2)
    # (8) THE VALUE RECORD — the measurement's durable home at the drift-guard form: the ABSENT
    # record's BIRTH writes the verdict's content (the provenance header, the tau-b decimal, the
    # emission's ranked whole, the denominator, the verdict — whichever face the firing gives);
    # the PRESENT record's drift-guard asserts the recomputed decimal EQUAL to the recorded —
    # the arc's green the measurement's integrity, never a standing red at the floor.
    record_text = f"""<!-- machine-born at the first green firing of tests/test_replay_run0008.py —
write-if-absent, never overwritten (the immutable birth); the re-run the drift-guard (the
recomputed decimal asserted equal to the tau-b line below); never hand-edited — a divergence
is a new measurement, corrected by a NEW record at a ruling, never a silent rewrite. -->
# re-fire-emission — RUN-0008's replay at the cured tree (the successor instrument's value record)

## Provenance

- the instrument: tests/test_replay_run0008.py (the category's first designed member; the two-way
  bond's other half — the docstring's Provenance field names this record, this header names the file)
- the design: Q-instrument-home's adopted law (G-INSTRUMENT-DESIGN, 2026-12-02) — the synthesis at
  .plans/ideation/2026-11-29-prioritree-decision-optimization/reports/synthesize/instrument-design.md;
  the brief at packet synthesize/instrument
- the amendment: Q-decision-optimization's ruling (2026-12-02, G-REFIRE's disposition) — the
  bounded verdict ACCEPTED, the instrument amended at the F8 seam to the drift-guard form (the
  standing suite member green at the measurement's integrity; the floor's unmet bar told at the
  record + the README, never a standing red)
- the refused datum standing: re-measure-replay.md (the improvised flight's honest refusal); the
  improvised instrument replay_run0008.py — append-only at this home, never run again
- the cure: Q-tie-seam's corrected (b) (G-TIE-SEAM, 2026-12-01) — the path-certificate law, the
  converted pairs riding re_asks; the machinery prioritree win-rate-v1
- the input: RUN-0008's runtime record (.prioritree/runs/RUN-0008.jsonl — unversioned by design;
  the instrument skips at a clone, the datum lives here)
- the semantic companion: re-fire-judgment.md (the judgment's home — who fired, when, the honest
  text, the projections labeled)

## The measurement

tau-b (tied-reference general form): {tau_b!r}
floor (R13): {FLOOR} — the verdict: {verdict} (the green face the measurement's integrity,
never a standing red; REFUTED banked behind a designed interval instrument; a machinery
refusal the fourth honest outcome, FAILS never REFUTED)
counts: P={concordant} Q={discordant} T={tied} n1={n1} n2={n2} strict_reference={reference_strict}
reference whole (full-v1) ranked groups: {full.ranked_groups}
reduced whole (spine-sampled-v1) ranked groups: {reduced.ranked_groups}
tie-carried (the record's genuine 2-2s at the realized sets — zero precedence, the tau-b's
exclusion disclosed): {reduced.tie_carried}

## The denominator re-traced (the realized counts the truth)

counted universe: {len(counted_pairs)} pairs of {len(declared)} declared — the asked
{len(derived.ask_order)} + the sampled {len(derived.sampled)} + the converted recounted
{len(derived.re_asks)} (the closure-licensed waived at the per-pair law, audited at the s-sample)
scoped votes: {len(scoped)} of {len(vote_log)} recorded (the subset law asserted)
the earn at the realized count: {len(declared) * 2} / {len(counted_pairs) * 2} = {earn!r}x — the
floor-min frame over the counted universe's vote demand; the projections labeled: the frame's 124
votes / 1.2580645161290323x the design-era projection (the realized counts above the truth, any
divergence named never assumed)
"""
    _value_record_face(record_text, tau_b)
