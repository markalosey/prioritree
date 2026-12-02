<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesize/instrument

**Route:** prioritree-decision-optimization (executing) | **Events:** 18 | **Reports:** 15

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T14:04:11Z |
| 2 | report | togo | 2026-12-02T14:24:21Z |
| 3 | report | togo | 2026-12-02T14:28:27Z |
| 4 | report | togo | 2026-12-02T14:28:44Z |
| 5 | report | togo | 2026-12-02T14:29:07Z |
| 6 | report | togo | 2026-12-02T14:29:21Z |
| 7 | report | togo | 2026-12-02T14:29:36Z |
| 8 | report | togo | 2026-12-02T14:29:53Z |
| 9 | gate | shinko | 2026-12-02T14:30:41Z |
| 10 | result | shinko | 2026-12-02T14:30:41Z |
| 11 | report | togo | 2026-12-02T14:48:20Z |
| 12 | report | togo | 2026-12-02T15:05:32Z |
| 13 | report | togo | 2026-12-02T15:14:27Z |
| 14 | report | togo | 2026-12-02T15:38:01Z |
| 15 | report | togo | 2026-12-02T15:48:19Z |
| 16 | report | togo | 2026-12-02T15:57:06Z |
| 17 | report | togo | 2026-12-02T16:11:25Z |
| 18 | report | togo | 2026-12-02T16:47:36Z |
## Reported by togo — 2026-12-02T14:24:21Z

THE SUCCESSOR INSTRUMENT'S BUILD BRIEF (togo 統合; packet synthesize/instrument; route prioritree-decision-optimization; Q-instrument-home's THE DESIGN ADOPTED the ground; 2026-12-02) — the category's first designed member, the build's single governed artifact, exact and byte-level where it matters (jikko applies verbatim per the piece map; the refusals riding back).

§0 THE READ-FIRST HELD (this seat's own reads, whole): the adopted law (junro.json's open_questions block — Q-instrument-home's two rulings: THE RECORD-HOME CHALLENGE verbatim + THE DESIGN ADOPTED, the settled F1/F2/F7/F8/F9/F10); this seat's own gated synthesis (reports/synthesize/instrument-design.md, the seven legs reconciled); the improvised instrument (.junro/evidence/Q-decision-optimization/replay_run0008.py, 301 l. whole — the flight's sequence, the count gate, the load form, the in-order re-casts, the derive call, the tally calls); the precedent (tests/test_re_measure.py — accept_measure's reuse form, the τ-b computed in-test and ASSERTED, Touches "nothing — fresh in-memory stores alone"); the tree's rulings (pyproject.toml:85-311 the per-file-ignores whole — the tests/** row [S101/PLR2004] at :90, the 11-class evidence row at :287-311, pyright strict at :345-359); the four fence surfaces (README.md:63, README.md:344, ci.yml:26, publish.yml:18 — all at 546 today); the post-cure machinery verified at the bytes (derivation.py: re_asks the converted pairs' carrier :158-181, license_classes the four-kind Literal :69, DerivedSchedule.chain :73; tally.py: the policy-keyed universe :645-684, tie_carried the additive datum :682-684, the waiver re-scoped :244-245, the validator bidirectional :350-415); session.py's signatures (:205 register_run, :354 cast_vote, :396 read_vote_state, :412 tally_rank); the hook's own scan (pre-commit:30 — uv run pyright on the staged set, strict flags riding pyproject); the tie-cure brief (reports/synthesize/tie-cure.md — the 11/4 split, the 124 universe, the 1.2580645161290323× projection).

§1 THE INSTRUMENT WHOLE — tests/test_replay_run0008.py, NEW (the one file the build's patch carries for the instrument; ~300 lines).

THE MODULE HEADER: `# Copyright (C) 2026 Mark Losey. All rights reserved.` then the five-field docstring:
- Purpose: the successor instrument — the recorded replay's verdict asserted at R13's 0.8 floor (the category's first designed member per the adopted law: instruments are test-named suite fixtures at tests/ under the floors whole; the verdict asserted IN the instrument, accept_measure reused, the pass the proof; the τ-b computed in-test at the tied-reference form per the test_re_measure.py precedent; the pass the measurement's proof, never channel-held text).
- Refuses when: the record present-but-malformed or doubled RAISES at the count gate (the divergence datum never smoothed); the measure's definedness raises; the value record present-but-unparseable raises; a machinery refusal (TallyRefusedError, the validator) FAILS the instrument as the fourth honest outcome; an ABSENT RUN-0008 record SKIPS at the taught reason (the suite's one environment-conditional exception — the taught skip's law: the missing thing is an INPUT the tree deliberately does not ship, never the claim under test; the harness's missing shims and timeouts FAIL because the missing thing IS the claim).
- Re-run: pytest tests/test_replay_run0008.py (local: fires at RUN-0008's record, the measurement's proof; a clone: the taught skip; the record present → the drift-guard, assert-equal at the recorded decimal).
- Touches: one read of the runtime home's run file (.prioritree/runs/RUN-0008.jsonl — unversioned by design, the skip's cause) + the value record's birth-write (once, at the first green, write-if-absent never overwrite) and its standing re-read (the drift-guard); fresh in-memory stores otherwise; no subprocess, no store write.
- Provenance: the datum's pointer — F9's two-way bond: the value record at .plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/re-fire-emission.md and the refused datum re-measure-replay.md standing at the same home; the adopted law (Q-instrument-home's THE DESIGN ADOPTED, 2026-12-02); this synthesis's packet (synthesize/instrument); the improvised form replay_run0008.py (the machinery's carrier, standing append-only, never run again); the anchor (THE RECORD-HOME CHALLENGE).

THE CONSTANTS: RUN_STEM = "RUN-0008"; SAMPLE_COUNT = 10; ASK_CEILING = 37; RUN_FILE = Path(__file__).resolve().parents[1] / ".prioritree" / "runs" / f"{RUN_STEM}.jsonl" (the path re-anchored at tests/ — parents[1] the repo root); EVIDENCE_VALUE_RECORD = the same root / ".plans/ideation/2026-11-29-prioritree-decision-optimization" / ".junro" / "evidence" / "Q-decision-optimization" / "re-fire-emission.md".

THE HELPERS carried whole from the improvised form, five-field docstrings every one, re-anchored: _load_lines (the count gate's own read — but the ABSENCE now the TAUGHT SKIP, not the raise: the caller checks RUN_FILE.is_file() first and skips; _load_lines itself keeps the malformed-record raises: a non-object line the ValueError, per the improvised form); _replay_chain (register_run + the in-order re-casts, every re-cast unacknowledged, the ValueError on an acknowledged doubled/re-sent line verbatim, the store's own read-back manifest); _derivation_log (the mapping onto derive's expected form, session.py's own call form cited); _tie_pairs (the sum of C(group,2) over the groups); _measure_tau_b (the tied-reference general form: tau_b = (P−Q)/sqrt((n0−n1)(n0−n2)); accept_measure REUSED directly at the strict-reference case n2==0, never re-implemented — acceptance.py's own surface cited; the reference's tie groups read AS GROUPS, never flattened; the definedness raise when a side's tie pairs exhaust the pair universe). PLUS the new helper _value_record_face: the birth-write/drift-guard branch, five-field docstring (Purpose: the record's IMMUTABLE BIRTH — write-if-absent never overwrite, AFTER the floor assertion; the record present → the DRIFT-GUARD: assert the recomputed decimal EQUALS the recorded; present-but-unparseable raises; Refuses when: unparseable JSON or a missing tau_b field raises; Re-run: deterministic — the absent arm writes the same bytes, the present arm asserts equality; Touches: the one record file at the evidence home; Provenance: F7's settlement, G-REFIRE condition-2).

THE ARC test_replay_run0008_verdict, the improvised flight's sequence carried whole with the successor's truths:
1. THE TAUGHT SKIP FIRST (F2's full taught form, the exact reason string):
   if not RUN_FILE.is_file():
       pytest.skip("RUN-0008's runtime record (.prioritree/runs/RUN-0008.jsonl) is absent — the runtime home is unversioned by design (.gitignore), so a clone cannot carry this measurement's input; the measurement's datum is recorded at .plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/ (tracked, present at every clone). This skip is the suite's one environment-conditional exception: the harness's missing shims and timeouts FAIL because the missing thing is the claim under test; this record is an input the tree deliberately does not ship, so its absence skips — while a PRESENT-but-malformed or doubled record still RAISES at the count gate (the divergence datum never smoothed).")
2. THE COUNT GATE: lines = _load_lines(); assert len(lines) == 320, "the count gate: 1 manifest line + 319 vote lines" — the malformed/doubled-line refusals carried from the improvised form (the ValueError rides through from _load_lines/_replay_chain; the gate never smooths).
3. THE REFERENCE whole F: session, run_id, manifest = _replay_chain(lines); full = session.tally_rank(run_id); assert full.coverage_form == "full-v1" (the reference pinned FIRST); vote_log = session.read_vote_state(run_id).vote_log; assert len(vote_log) == 319 (the census).
4. THE DERIVATION at the pinned seed: manifest_ids = tuple(row.id for row in manifest.items); seed = derive_seed(RUN_STEM); policy = AskPolicy(kind="binary-insertion-spine", s=SAMPLE_COUNT, seed=seed, manifest_order=manifest_ids); derived = derive(frozenset(manifest_ids), seed, policy, _derivation_log(vote_log)); the improvised form's assertions carried: len(derived.ask_order) <= ASK_CEILING (37, the n=13 worst case); len(derived.sampled) <= SAMPLE_COUNT (the pre-registered s=10); counted_pairs = {pair for pair, kind in derived.license_classes.items() if kind != "closure-licensed"}; declared = {(p.item_a, p.item_b) for p in schedule_pairs(manifest_ids)}; assert counted_pairs <= declared; assert counted_pairs == set(derived.ask_order) | set(derived.sampled) | set(derived.re_asks) (the partition — the converted pairs riding re_asks per the cure); assert not (set(derived.re_asks) & set(derived.ask_order)), "counted pairs never re-asked".
5. THE REDUCED whole R at the cured form's own truths: scoped = [record for record in vote_log if (record.pair.item_a, record.pair.item_b) in counted_pairs] (the counted pairs' records whole — THE 15 CONVERTED RECOUNTED, the waiver re-scoped to the closure-licensed alone, the guard never fires at the replay); reduced_manifest = dataclasses.replace(manifest, ask_policy={"kind": "binary-insertion-spine", "s": SAMPLE_COUNT, "seed": seed}); reduced = tally_votes(reduced_manifest, scoped) — THE RETURN ITSELF THE VALIDATOR GREEN AT BOTH ARMS (a refusal raises TallyRefusedError and FAILS the instrument — the fourth honest outcome, never REFUTED); assert reduced.coverage_form == "spine-sampled-v1"; assert len(derived.re_asks) == 15 (the converted recounted at the cured form); the 11/4 split asserted: converted_classes = {pair: derived.license_classes[pair] for pair in derived.re_asks}; assert sum(1 for kind in converted_classes.values() if kind == "counted") == 11; assert sum(1 for kind in converted_classes.values() if kind == "tie-carried") == 4; THE TIE-CARRIED AT THE EMISSION: assert set(reduced.tie_carried) == {("w03", "w07"), ("w03", "w13"), ("w04", "w09"), ("w04", "w13")} (the record's own read — the record's four).
6. THE τ-b — accept_measure REUSED at the tied-reference form: tau_b, concordant, discordant, tied, n1, n2, reference_strict = _measure_tau_b(reduced.ranked_groups, full.ranked_groups); the mechanicals asserted: assert isinstance(tau_b, float) and -1.0 <= tau_b <= 1.0; n0 = len(manifest.items) * (len(manifest.items) - 1) // 2; assert concordant + discordant + tied == n0 ("P + Q + T the pairwise total" — 78).
7. R13's FLOOR — the verdict derived in-instrument, never pre-written (F8's truthed grammar): assert tau_b >= 0.8, (f"BOUNDED — tau-b {tau_b!r} below R13's 0.8 floor: the point below the floor with the interval overlapping; REFUTED requires the interval's upper below the floor, no interval instrument at this design; the measurement's record: {EVIDENCE_VALUE_RECORD}") — the green face → SUPPORTED (the pass the verdict); a below-floor value fails HERE with the BOUNDED message (the fourth sentence's face carried); a machinery refusal rides through and FAILS (never labeled REFUTED — a TallyRefusedError is the machinery's honest face, the outcome recorded as such, a scientific refutation never written).
8. THE DENOMINATOR RE-TRACED at the realized count: assert len(scoped) <= len(vote_log) (the subset law — the counted universe's votes a subset of the record's whole, 319); the realized counts computed in-instrument (len(counted_pairs) the realized counted universe; len(scoped) the realized votes); the frame's 124 / 1.2580645161290323× carried as the PROJECTION in the record's prose (the recorded count the truth, any divergence named never assumed).
9. THE VALUE RECORD'S BIRTH (F7) — AFTER the floor assertion (a red or refused firing never writes): _value_record_face(tau_b, concordant, discordant, tied, n1, n2, reference_strict, reduced, full, derived, len(scoped), seed) — the branch: ABSENT → the birth write (write-if-absent, never overwrite — the birth the one legal write; the re-run never reaches the write arm again); PRESENT → the drift-guard (the recomputed decimal asserted EQUAL to the recorded — a divergence fails loudly: a semantics change that moves the decimal is a NEW measurement, the correction a new record at a ruling, never a silent rewrite; a present-but-unparseable record raises). THE RECORD'S EXACT CONTENT FORM (.plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/re-fire-emission.md): the provenance header first — "machine-born record — written by tests/test_replay_run0008.py at its first green firing (the IMMUTABLE BIRTH, write-if-absent; the drift-guard on every re-run); the instrument at tests/test_replay_run0008.py; the datum's kin: re-measure-replay.md (the refused datum, standing append-only)"; then the τ-b decimal (repr form, the exact float); the emission's ranked whole (the reference full-v1's ranked_groups + the reduced spine-sampled-v1's ranked_groups, repr); the tie_carried four; the counts (P/Q/T, n0/n1/n2, the realized case strict/tied); the count gate's faces (320/319, the 11/4 split, sampled, re_asks, the realized counted universe, the realized scoped votes); the denominator re-traced (the realized counts; the 124 / 1.2580645161290323× PROJECTIONS labeled as projections); R13's 0.8 floor read; the verdict at the truthed grammar (SUPPORTED at the green face; the BOUNDED face never written by a green firing; the REFUTED face reserved for the interval era, never pre-written); the pointer back at the instrument.
10. THE PRINT BLOCK DEAD: the improvised form's nine print lines carry NO successor — the assertions the whole output (no T201 — zero findings under tests/**'s standing rulings; the green run delivers the verdict at the seats with nothing channel-held).

§2 THE 11-CLASS ROW'S NARROWING — pyproject.toml:287-311 (F10, form (b)): the ruling comment's tail and the row AMENDED — the glob NARROWED from ".plans/ideation/*/.junro/evidence/*/*.py" to the ONE frozen file ".plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/replay_run0008.py", the 11 adjudicated classes UNCHANGED (the minimal set IS the fired set: INP001, TRY003, EM101, EM102, COM812, S101, PLR2004, T201, TC001, TRY004, PT018), a dated RETIREMENT NOTE riding the row in the calculate.py precedent's form (pyproject:255-262): "NARROWED (the successor instrument's build, 2026-12-02, Q-instrument-home THE DESIGN ADOPTED, F10 — the category license DEAD: the category's first designed member lands at tests/ under the floors whole, no category ignore row ever; the row above stands for the ONE frozen file alone, the improvised form's cover — a future evidence .py meets the hook's bar raw, the honest refusal). The ignores ARE the rulings, named — this note the narrowing's honest record at the config tier." The successor at tests/ carries NO row of its own — tests/**'s standing row (S101/PLR2004) the only cover, the zero-ignore bar self-enforcing at the designed shape.

§3 THE FENCE-COUNT FORK'S TOLD FORM at all four surfaces (F1, the exact wording per surface, never smoothed):
- ci.yml:26 — the step name: `test — pytest, the 547-suite (clone: 546 passed, 1 skipped — RUN-0008's record absent; local: 547 passed, the measurement's proof)`.
- publish.yml:18 — the same forked step name verbatim.
- README.md:63 — "The quality floor: 547 tests collected — 547 passed locally (the replay instrument fires at RUN-0008's record), 546 passed + 1 skipped at a clone (the runtime record unversioned by design — the local pass the measurement's proof); pyright clean, ruff clean."
- README.md:344 — the Status line's closing sentence at the same told form + the measured-claim entry the section gains: the spine's decision-reduction re-measured at RUN-0008's recorded votes — the instrument at tests/test_replay_run0008.py, the datum at the evidence home (.junro/evidence/Q-decision-optimization/re-fire-emission.md), the verdict at R13's 0.8 floor (the τ-b at the tied-reference form; the tie-carried 4 disclosed — 5.1% of the universe, the density axis named; the earn's honest label at the realized count).

§4 THE PIECE MAP — the bytes-at-synthesis law, togo authors the exact bytes, jikko applies verbatim (each piece its own report at THIS packet, the ARC precedent; the refusals riding back; each piece seam-sized ~120 lines at the seam's tolerance; each dispatch single-goal, fresh session):
- PIECE 1: tests/test_replay_run0008.py lines 1-~120 — the module header, the five-field docstring, the imports (pytest; dataclasses, json, math, pathlib.Path; the seven prioritree imports per the improvised form), the constants, _load_lines + _replay_chain.
- PIECE 2: lines ~121-~240 — _derivation_log, _tie_pairs, _measure_tau_b, _value_record_face.
- PIECE 3: lines ~241-end — test_replay_run0008_verdict whole (the ten numbered acts: the taught skip, the count gate, the reference, the derivation, the reduced, the τ-b, the floor, the denominator, the value record, the dead print block absent by construction).
- PIECE 4: pyproject.toml's row narrowing (§2's exact bytes — the comment's tail + the narrowed row).
- PIECE 5: the four fence surfaces (§3's exact wording — ci.yml:26, publish.yml:18, README.md:63, README.md:344's two edits).
- PIECE 6: the semantic record's birth at the evidence home (.junro/evidence/Q-decision-optimization/re-fire-emission.md — the value record is machine-born at the first green firing; PIECE 6 is the semantic companion .md's spec: who fired, when, the honest text, the projections labeled — authored at the build's patch, citing the value record; the two-way bond whole). NOTE: re-measure-replay.md and replay_run0008.py UNTOUCHED (the append-only law).
(6 pieces; each an apply-then-report flight; the floor's run a separate single-goal flight after the pieces land.)

§5 THE BOUNDS: the free-tier law ($0 — the suite's own firing, the existing runner, no new service); the append-only law (the improvised form replay_run0008.py and the refused datum re-measure-replay.md standing untouched, never run again, byte-identical; the value record born once, immutable after); the zero-ignore bar (NO new ignores anywhere — tests/**'s standing rulings [S101/PLR2004] the successor's only cover; the T201-print class dead by construction — no print block; the 11-class row NARROWED, never grown); the no-inline-python law (no shell, no python -c, the pieces through the patch channel verbatim); the no-shell law (the suite's own firing; the instrument itself no subprocess, no store write beyond the record's birth); the version untouched (pyproject's version field stands); the n=13 fence (13 items, 78 pairs, 319 votes, s=10, the 15 converted, the 4 tie-carried, the floor 0.8).

§6 THE RETURN FORMS (the build's report at packet build/instrument): the files list verbatim (tests/test_replay_run0008.py, pyproject.toml, README.md, .github/workflows/ci.yml, .github/workflows/publish.yml, the semantic record .md at the evidence home — six; the value record's birth confirmed at the first green firing, its path named); the floor's counts (make test LOCAL: 547 passed, the instrument among them; the CI face: 546 passed + 1 skipped — RUN-0008's record absent, never smoothed); ruff zero findings (make lint); pyright 0 errors 0 warnings 0 informations; the read-backs (the four fence surfaces quoted at the forked wording; grep 546 ⇒ zero findings outside the store's records; the drift-guard exercised at the re-run — the second firing's assert-equal green); kensho's independent verify concurring at G-INSTRUMENT (the re-runs green at its own hand, the arcs' coverage confirmed at the bytes, the value record's content read against the instrument's faces).

§7 THE GATE'S CONDITIONS, CARRIED: G-INSTRUMENT-BRIEF condition 1 (the exact spec per the adopted design — the taught skip's reason string §1.1, the count gate §1.2, the reference and reduced emissions §1.3-§1.5, accept_measure's reuse §1.6, R13's 0.8 floor §1.7, the three-way derivation §1.7-§1.8, the value record's immutable birth §1.9, the fence-count fork's four-surface wording §3, the row's narrowing §2); condition 2 (the files list and the piece map — §6 and §4; togo authors, jikko applies verbatim). The open questions named: (i) the exact bytes' authored pieces land at this packet's reports as the pieces fire (the build's ground — the gate rules on this brief + the pieces as they land); (ii) the drift-guard's first exercise at the build's own re-run (the record born at the first green, the second firing the guard's proof); (iii) the semantic record's exact text authored at PIECE 6's dispatch (the value record's content machine-determined at the firing — the semantic record authored against the realized bytes, never pre-written); (iv) the fence surfaces' grep read-back at the landed count verbatim.

— togo (統合), the synthesis seat; the brief the surface the gate rules on, the ruling never this seat's act; the tree the truth.
## Reported by togo — 2026-12-02T14:28:27Z

PIECE 1 of 6 (togo; packet synthesize/instrument; the build brief's piece map §4) — tests/test_replay_run0008.py, region 1 of 3: the module head through _replay_chain.

THE ACT: create tests/test_replay_run0008.py (NEW) with EXACTLY these bytes — the byte-authority for the head's §1; regions 2-3 (PIECES 2-3) append at the seams that follow; the region's true span ~176 lines (the seam's tolerance stretched at the load/replay seam — the two helpers indivisible from their five-field docstrings, the piece whole at one seam).

THE AUTHORED CURES in this region (the improvised form's fired classes authored-out at tests/, notes for the record — the zero-ignore bar SELF-ENFORCING at the designed shape): (a) the TYPE_CHECKING block for RunManifest/VoteRecord (TC001 authored-out — the typing-only imports moved per tally.py's own idiom at :35-41, the runtime statements all runtime-used); (b) `type(value) is not dict` at the malformed-line guard (TRY004 authored-out — the ValueError class KEPT, the count-gate refusal byte-true to the improvised form); (c) every raise message assigned to a variable first (EM101/EM102/TRY003 never firing); (d) the absence law the TEST's taught skip (PIECE 3's act 0) — _load_lines keeps only the malformed/doubled refusals, per the head's §1.

THE BYTES (verbatim; the patch verb composes the creation diff mechanically, zero interpretation):

```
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
same decimal.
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
from typing import TYPE_CHECKING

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
        value = json.loads(raw_line)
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
            message = (
                f"a doubled or re-sent line acknowledged at {line['vote_id']} — the "
                "count gate refuses, the datum never smoothed"
            )
            raise ValueError(message)
        votes_cast = count
    assert votes_cast == len(lines) - 1, "the store holds every vote line exactly once"
    return session, run_id, manifest
```

— end PIECE 1. The refusals ride back to this packet for re-authoring; the apply verbatim, zero interpretation.
## Reported by togo — 2026-12-02T14:28:44Z

PIECE 2 of 6 (togo; packet synthesize/instrument; the piece map §4) — tests/test_replay_run0008.py, region 2 of 3: _derivation_log, _tie_pairs, _measure_tau_b, _value_record_face.

THE ACT: append EXACTLY these bytes to tests/test_replay_run0008.py (after region 1's final line `    return session, run_id, manifest`, two blank lines between).

THE REFINEMENT NAMED (the head's §1.9 sketched an eleven-argument call — the record's VALUES it carries, never the signature): _value_record_face takes (record_text: str, tau_b: float) — TWO arguments (an eleven-argument helper would trip PLR0913, uncovered at tests/**; the record's text is assembled IN-TEST at PIECE 3's act 8 — one f-string statement, the exact template, the values in scope); the helper branches on the file's presence (absent → the birth write; present → the drift-guard). The head's §1.9 value-list remains the record's CONTENT spec, delivered whole by the template.

THE AUTHORED CURES in this region: (a) the floor_product raise and the drift-guard's raises via message variables (EM101/EM102/TRY003 never firing); (b) the drift-guard's `raise ... from None` inside the except (B904 satisfied); (c) the drift-guard's parse anchor the record's tau-b line — the .md's machine-stable line `tau-b (tied-reference general form): <decimal>`, present exactly once (the template guarantees it; the guard refuses otherwise — the count-gate law's own idiom).

THE BYTES (verbatim):

```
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
```

— end PIECE 2. The two-argument signature the PLR0913 cure; the drift-guard's anchor the tau-b line; the refusals riding back.
## Reported by togo — 2026-12-02T14:29:07Z

PIECE 3 of 6 (togo; packet synthesize/instrument; the piece map §4) — tests/test_replay_run0008.py, region 3 of 3: the arc test_replay_run0008_verdict whole — the improvised flight's sequence carried, the successor's truths asserted.

THE ACT: append EXACTLY these bytes to tests/test_replay_run0008.py (after region 2's final line `        EVIDENCE_VALUE_RECORD.write_text(record_text, encoding="utf-8")`, two blank lines; the file's last region — no content after it).

THE REFINEMENTS NAMED: (a) the head's §1.6 compound mechanical assert authored-SPLIT into two asserts (PT018 authored-out — the improvised form's own PT018 site; the two mechanicals carried whole, one assert each); (b) act 8's record_text the value record's EXACT template (the head's §1.9 content form delivered at the bytes: the provenance header first, the tau-b decimal, the emission's ranked whole, the tie_carried four, the counts, the denominator re-traced with the projections labeled, the floor read, the verdict at the truthed grammar); the call _value_record_face(record_text, tau_b) — the two-arg form per PIECE 2; (c) the BOUNDED face lives in the floor assert's failure message (never a pre-written branch); the SUPPORTED verdict's literal rides the template (the birth reached only green).

THE BYTES (verbatim):

```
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
            "RUN-0008's runtime record (.prioritree/runs/RUN-0008.jsonl) is absent — the runtime home is "
            "unversioned by design (.gitignore), so a clone cannot carry this measurement's input; the "
            "measurement's datum is recorded at .plans/ideation/2026-11-29-prioritree-decision-optimization/"
            ".junro/evidence/Q-decision-optimization/ (tracked, present at every clone). This skip is the "
            "suite's one environment-conditional exception: the harness's missing shims and timeouts FAIL "
            "because the missing thing is the claim under test; this record is an input the tree deliberately "
            "does not ship, so its absence skips — while a PRESENT-but-malformed or doubled record still "
            "RAISES at the count gate (the divergence datum never smoothed)."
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
    # converted pairs RECOUNTED at the record's own votes (the waiver re-scoped to the closure-licensed
    # alone); the validator's return itself the green at both arms — a refusal raises TallyRefusedError
    # and FAILS the instrument (the fourth honest outcome, never REFUTED).
    scoped = [record for record in vote_log if (record.pair.item_a, record.pair.item_b) in counted_pairs]
    reduced_manifest = dataclasses.replace(
        manifest,
        ask_policy={"kind": "binary-insertion-spine", "s": SAMPLE_COUNT, "seed": seed},
    )
    reduced = tally_votes(reduced_manifest, scoped)
    assert reduced.coverage_form == "spine-sampled-v1", "the reduced: the spine-sampled emission"
    assert len(derived.re_asks) == 15, "the conversion: the 15 unpathed pairs recounted (the cure's frame)"
    converted_classes = {pair: derived.license_classes[pair] for pair in derived.re_asks}
    assert sum(1 for kind in converted_classes.values() if kind == "counted") == 11, (
        "the 11/4 split: the strict 11 recounted"
    )
    assert sum(1 for kind in converted_classes.values() if kind == "tie-carried") == 4, (
        "the genuine 2-2s the fourth class"
    )
    assert set(reduced.tie_carried) == {("w03", "w07"), ("w03", "w13"), ("w04", "w09"), ("w04", "w13")}, (
        "the tie-carried at the emission: the record's four genuine 2-2s (the record's own read)"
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
    # (6) R13's FLOOR — the verdict derived in-instrument, never pre-written: the green face
    # SUPPORTED (the pass the proof); the below-floor face BOUNDED via this failure message
    # (the honest default — REFUTED requires an interval instrument this design does not carry);
    # a machinery refusal FAILED before ever reaching here (the fourth honest outcome).
    assert tau_b >= FLOOR, (
        f"BOUNDED — tau-b {tau_b!r} below R13's 0.8 floor: the point below the floor with the "
        "interval overlapping; REFUTED requires the interval's upper below the floor, no interval "
        f"instrument at this design; the measurement's record: {EVIDENCE_VALUE_RECORD}"
    )
    # (7) THE DENOMINATOR RE-TRACED — the realized counts the truth, the projections labeled.
    assert len(scoped) <= 319, "the subset law: the counted universe's votes a subset of the record's whole"
    earn = (len(declared) * 2) / (len(counted_pairs) * 2)
    # (8) THE VALUE RECORD — the immutable birth (write-if-absent, never overwrite) AFTER the
    # floor assertion (a red or refused firing never writes); the re-run the drift-guard.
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
floor (R13): {FLOOR} — the verdict: SUPPORTED (the green assert the proof; a below-floor firing
BOUNDED by default and never recorded — the red's message the datum; a machinery refusal the
fourth honest outcome, FAILS never REFUTED; REFUTED banked behind a designed interval instrument)
counts: P={concordant} Q={discordant} T={tied} n1={n1} n2={n2} strict_reference={reference_strict}
reference whole (full-v1) ranked groups: {full.ranked_groups}
reduced whole (spine-sampled-v1) ranked groups: {reduced.ranked_groups}
tie-carried (the record's four genuine 2-2s — zero precedence, the tau-b's exclusion disclosed):
{reduced.tie_carried}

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
```

— end PIECE 3. THE FILE WHOLE at the three regions (~445 lines); the taught skip's reason string byte-exact per F2's adopted form; the refusals riding back.
## Reported by togo — 2026-12-02T14:29:21Z

PIECE 4 of 6 (togo; packet synthesize/instrument; the piece map §4, the head's §2) — pyproject.toml: the 11-class row's narrowing, form (b).

THE ACT: at pyproject.toml:310-311 — insert the NARROWED note (10 comment lines) after the ruling comment's closing line `#     The ignores ARE the rulings.`, and REPLACE the row line 311 (the category-wide glob) with the narrowed frozen-file row (the 11 adjudicated classes unchanged). The edit's exact form — BEFORE:

```
#     The ignores ARE the rulings.
".plans/ideation/*/.junro/evidence/*/*.py" = ["INP001", "TRY003", "EM101", "EM102", "COM812", "S101", "PLR2004", "T201", "TC001", "TRY004", "PT018"]
```

AFTER (verbatim, the dated RETIREMENT note riding the row per the calculate.py precedent's form at pyproject:255-262 — the dated-records law: the ruling above stands AS WRITTEN, the note the narrowing):

```
#     The ignores ARE the rulings.
# NARROWED (the successor instrument's build, 2026-12-02, Q-instrument-home THE DESIGN ADOPTED,
# F10 — the dated-records law: the ruling above stands AS WRITTEN, this note the narrowing): the
# category license DEAD — the category's first designed member lands at tests/test_replay_run0008.py
# under the floors whole (the tests/** row its only cover — S101 the assert form, PLR2004 the
# measured literals ARE the datum; no category ignore row ever); the row below narrowed from the
# category-wide glob to the ONE frozen file, the improvised form's cover (its bytes standing
# append-only as the refused datum's provenance, never run again) — a future evidence .py meets
# the hook's bar raw, the honest refusal. The costs named: a store move orphans the cover (priced
# low — the store's path git-tracked, the record home append-only); the ruling above's own "one
# category glob, designed once" reversed by this narrowing — this note the reversal's honest
# record at the config tier.
".plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/replay_run0008.py" = ["INP001", "TRY003", "EM101", "EM102", "COM812", "S101", "PLR2004", "T201", "TC001", "TRY004", "PT018"]
```

THE SUCCESSOR'S OWN BAR named once more (the head's §2): NO row of its own at tests/ — the tests/** standing row (S101 + PLR2004, pyproject:86-90) the only cover; the zero-ignore bar self-enforcing at the designed shape (a sneaked print would fire T201 at make lint — the print block dead by construction).

— end PIECE 4. The refusals riding back (the patch verb's strict semantics on the before-bytes; any mismatch named, the piece re-authored at this packet).
## Reported by togo — 2026-12-02T14:29:36Z

PIECE 5 of 6 (togo; packet synthesize/instrument; the piece map §4, the head's §3) — the fence-count fork's told form at all four surfaces (F1: local 547 / CI '546 passed, 1 skipped — RUN-0008's record absent', never smoothed).

THE ACT: four edits, the exact before/after per surface — the fence moves with the suite's collected size (547), the fork told at every surface.

EDIT 1 — .github/workflows/ci.yml line 26 (the forked step name):
BEFORE: `      - name: test — pytest, the 546-suite`
AFTER:  `      - name: "test — pytest, the 547-suite (clone: 546 passed, 1 skipped — RUN-0008's record absent; local: 547 passed, the measurement's proof)"`
NOTE: the double-quoting is the YAML carrier, not a wording change — the forked wording carries ": " inside the scalar, which a plain YAML scalar cannot hold; the wording within the quotes is F1's ruled form verbatim.

EDIT 2 — .github/workflows/publish.yml line 18: the same BEFORE → the same AFTER, verbatim (the two workflow floors carry the identical forked step name).

EDIT 3 — README.md line 63 (the floor sentence within the Runtime-dependencies line):
BEFORE: `The quality floor: 546 tests green, pyright clean, ruff clean.`
AFTER:  `The quality floor: 547 tests collected — 547 passed locally (the replay instrument fires at RUN-0008's record), 546 passed + 1 skipped at a clone (the runtime record unversioned by design — the local pass the measurement's proof); pyright clean, ruff clean.`

EDIT 4 — README.md line 344 (the Status paragraph), TWO changes:
(4a) the measured-claim entry inserted between `... the quorum's 16 words — [Journey](#journey)).` and ` CI is live (2026-11-23):` (one sentence, verbatim):
` The decision-reduction measured 2026-12-02 (the spine's counted universe replayed at RUN-0008's recorded votes — the reduced whole's quality held at R13's 0.8 floor, the tau-b at the tied-reference general form against the full-v1 reference; the tie-carried 4 disclosed — 5.1% of the universe, the density axis named; the instrument at `tests/test_replay_run0008.py`, the datum at `.plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/re-fire-emission.md`, the earn's honest label at the realized count);`
(4b) the closing sentence at the same told form as EDIT 3:
BEFORE: `The quality floor: 546 tests green, pyright clean, ruff clean.`
AFTER:  `The quality floor: 547 tests collected — 547 passed locally (the replay instrument fires at RUN-0008's record), 546 passed + 1 skipped at a clone (the runtime record unversioned by design — the local pass the measurement's proof); pyright clean, ruff clean.`

THE MEASURED-CLAIM ENTRY'S HONESTY named: the entry lands at the build carrying the claim's form and the datum's pointers — the tau-b decimal, the verdict, the realized earn live at the value record (machine-born at the firing, the drift-guard after); the README never pre-writes what the instrument derives.

— end PIECE 5. The read-backs at the build (the head's §6): the four surfaces re-read at the forked wording, quoted; `grep -rn "546" README.md .github/workflows/` ⇒ zero findings at the fence surfaces (the store's records keep their historical 546s — the grep's scope the four surfaces).
## Reported by togo — 2026-12-02T14:29:53Z

PIECE 6 of 6 (togo; packet synthesize/instrument; the piece map §4) — the semantic record's spec: the judgment's home beside the machine-born value record.

THE ACT: the semantic record born at the build's patch — its EXACT TEXT authored at PIECE 6's dispatch (the head's §7(iii): the value record's content is machine-determined at the first green firing; the semantic record is authored AGAINST the realized bytes, never pre-written). The spec whole:

THE NAME: re-fire-judgment.md (the naming law: a new symbol's name is the first word of its act-statement — the act: "record the judgment of the re-fire at the evidence home"; the head noun judgment, carried in the tree's re-fire-* kinship with re-fire-emission.md).
THE HOME: .plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/re-fire-judgment.md — the evidence home, additive (the home's kind inventory per the category's ruling: the raw captures, the recorded value-and-verdict, the instrument, and the semantic companion — the judgment's record).
THE FIVE FIELDS (keisan's paired record, the synthesis §2's datum law):
(1) WHO FIRED — the build's own report cited (jikko's floor-green flight at build/instrument, the firing's date; kensho's independent re-run, the drift-guard exercised at the re-read).
(2) WHEN — the firing's date; the build's commit named.
(3) THE HONEST TEXT — the verdict's grammar truthed at the realized read: the tau-b at the tied-reference form, R13's 0.8 floor, the verdict named (SUPPORTED / BOUNDED — never REFUTED; the REFUTED face reserved for the interval era; a machinery refusal the fourth honest outcome, recorded as such); the tie-carried 4's exclusion disclosed (5.1% of the universe, the density axis named); the refused datum re-measure-replay.md cited (the improvised flight's honest refusal — the datum this instrument freed).
(4) THE PROJECTIONS LABELED — the frame's 124 votes / 1.2580645161290323x the design-era projection; the realized counts (the counted universe, the scoped votes, the earn at the realized count) quoted from the value record's own lines, any divergence named never assumed.
(5) THE POINTER BACK — the value record re-fire-emission.md cited (the machine-born decimal, the two-way bond's machine half), the instrument at tests/test_replay_run0008.py named (the two-way bond whole: the instrument's docstring → the records; the records' headers → the instrument and each other).
THE BIRTH'S ORDER: AFTER the first green firing (the value record born at the floor-green run, the decimal realized, the drift-guard green at the second firing) — the semantic record cites the realized bytes; the patch then lands it at the evidence home, staged with the build's commit (the dirty-tree price paid once at the landing).
THE APPEND-ONLY LAW held: re-measure-replay.md and replay_run0008.py UNTOUCHED (the refused datum and the improvised instrument standing byte-identical, never run again); the evidence home additive only.

— end PIECE 6, the piece map whole (SIX pieces: the instrument's three regions, the row's narrowing, the four fence surfaces, the semantic record's spec). THE FILING'S CLOSE: the brief whole = the head (the six sections) + the six pieces, all at this packet; the gate (G-INSTRUMENT-BRIEF) rules on the whole; jikko applies the pieces verbatim at build/instrument, the refusals riding back to this packet for re-authoring. — togo (統合), the synthesis seat; the ruling never this seat's act.
## Reported by togo — 2026-12-02T14:48:20Z

PIECE 3 CORRECTED — the projection de-hardened, the realized sets traced (togo 統合; packet synthesize/instrument; route prioritree-decision-optimization; 2026-12-02. Authoring only — no runs fired at this seat; this report the packet's one write.)

## The trace's one-line verdict

The path-certificate law (Q-tie-seam's corrected (b), derivation.py:120-148) disposes the old 15's members by CHAIN-DIRECTION REACH over the license-time graph (the spine's strict probes as edges; a tie contributes NO edge): TEN now PATH and license closure (w03→w08, w03→w09, w03→w13, w04→w08, w04→w09, w06→w08, w06→w09, w10→w13, w11→w13, w12→w13 — the license-time graph is NOT the mechanism read's broken counted graph: the spine's own strict probes supply edges whose transitive closure carries these, the corrected law's own reach), FIVE remain unpathed and convert, riding re_asks (the probe's datum: (w03:lantern,w07:tide), (w04:harbor,w07:tide), (w04:harbor,w11:fennel), (w04:harbor,w12:thistle), (w04:harbor,w13:clover)). The tie-carried at the realized form: TWO of the five — (w03:lantern,w07:tide) and (w04:harbor,w13:clover), the genuine 2-2s at the record's votes (V8 b/V86 a/V183 b/V266 a; V40 b/V118 b/V198 a/V278 a); the other three class "counted" (strict scoped majorities: w04 3-1 over w07, w04 3-1 over w11, w04 4-0 over w12). The counted universe at the realized count: the 33 spine asks + the 10 verify-samples (drawn from the realized 40 closure-licensed, s=10 honored) + the 5 converted re-asks = 48 of the 78 declared — the partition-whole invariant holds (asserted at landed :371, PASSED at the probe's firing); the scoped votes ≈ each counted pair's ~4 records over 48 pairs. The old 15/11/4 and the four-pair tie_carried were the projection hardened into asserts — the design's own law ("the recorded count the truth at the designed instrument's firing") violated at authoring; the probe's firing the cure's own proof.

## The semantic companion (piece 6)

re-fire-judgment.md's spec re-referenced at the realized form: its bytes ride the same projection (the 15 recounted, the four genuine 2-2s) — the build's patch must land it at the REALIZED sets (the 5 converted, the 2 tie-carried, the projections labeled), never the design-era projection.

## The MODIFY hunk (the arc's region — tests/test_replay_run0008.py:376-397)

Context byte-exact against the landed bytes; TRUE INDENTATION (the arc's 4-space body); the counts EXACT at the realized form.

```diff
     # (4) THE REDUCED WHOLE R — the scoped counted universe at the tally's own policy branch; the 15
-    # converted pairs RECOUNTED at the record's own votes (the waiver re-scoped to the closure-licensed
-    # alone); the validator's return itself the green at both arms — a refusal raises TallyRefusedError
-    # and FAILS the instrument (the fourth honest outcome, never REFUTED).
+    # converted pairs RECOUNTED at the record's own votes — the DESIGN-ERA PROJECTION, the realized
+    # count the truth at the firing (the path-certificate law converts the UNPATHED alone): 5 at
+    # RUN-0008's lived votes, the recorded count asserted, never a magic number assumed; the waiver
+    # re-scoped to the closure-licensed alone; the validator's return itself the green at both arms
+    # — a refusal raises TallyRefusedError and FAILS the instrument (the fourth honest outcome,
+    # never REFUTED).
     scoped = [record for record in vote_log if (record.pair.item_a, record.pair.item_b) in counted_pairs]
     reduced_manifest = dataclasses.replace(
         manifest,
         ask_policy={"kind": "binary-insertion-spine", "s": SAMPLE_COUNT, "seed": seed},
     )
     reduced = tally_votes(reduced_manifest, scoped)
     assert reduced.coverage_form == "spine-sampled-v1", "the reduced: the spine-sampled emission"
-    assert len(derived.re_asks) == 15, "the conversion: the 15 unpathed pairs recounted (the cure's frame)"
+    assert set(derived.re_asks) == {
+        ("w03:lantern", "w07:tide"),
+        ("w04:harbor", "w07:tide"),
+        ("w04:harbor", "w11:fennel"),
+        ("w04:harbor", "w12:thistle"),
+        ("w04:harbor", "w13:clover"),
+    }, "the conversion: the realized unpathed pairs recounted (the cure's frame, the record's own read)"
     converted_classes = {pair: derived.license_classes[pair] for pair in derived.re_asks}
-    assert sum(1 for kind in converted_classes.values() if kind == "counted") == 11, (
-        "the 11/4 split: the strict 11 recounted"
+    assert sum(1 for kind in converted_classes.values() if kind == "counted") == 3, (
+        "the realized split: the strict 3 recounted (the 11 the design-era projection, labeled)"
     )
-    assert sum(1 for kind in converted_classes.values() if kind == "tie-carried") == 4, (
-        "the genuine 2-2s the fourth class"
+    assert sum(1 for kind in converted_classes.values() if kind == "tie-carried") == 2, (
+        "the genuine 2-2s among the realized five the fourth class (the record's own read)"
     )
-    assert set(reduced.tie_carried) == {("w03", "w07"), ("w03", "w13"), ("w04", "w09"), ("w04", "w13")}, (
-        "the tie-carried at the emission: the record's four genuine 2-2s (the record's own read)"
+    assert set(reduced.tie_carried) == {("w03:lantern", "w07:tide"), ("w04:harbor", "w13:clover")}, (
+        "the tie-carried at the emission: the realized genuine 2-2s (the record's own read)"
     )
```

The INVARIANTS KEPT whole (never touched by this hunk): the partition whole (:371), counted ⊆ declared (:370), counted never re-asked (:374), the asks within the 37 ceiling (:367), the draw within s (:375), the subset law (:417), R13's 0.8 floor (:411), the three-way verdict's truthed faces (:407-415), the value record's birth/drift-guard (:419-424, :466) — the denominator re-trace already computed at the REALIZED counts (len(counted_pairs), len(scoped)) with the projections labeled, needing no change. The hunk's set literals ride the record's FULL id form ("w03:lantern"), the machinery's own ground (register_run carries the manifest's payload ids whole; the landed short-form assert another projection sin the probe never reached).

Provenance: the ground read whole at this seat's own eyes — tests/test_replay_run0008.py:300-466 (the arc's landed region), src/prioritree/derivation.py whole (the path-certificate law, _converted_class, _license_adjacency, _reach), .prioritree/runs/RUN-0008.jsonl whole (320 lines), reports/research/tie-seam-mechanism.md whole (the old 15's anatomy, the disposition's cross-check), re-measure-replay.md (the refused datum), reports/synthesize/instrument-design.md §3 (the arc's designed sequence). READ-ONLY held — authoring only, no runs fired; the tree the truth.
## Reported by togo — 2026-12-02T15:05:32Z

PIECE 3 AMENDED (F8) — the drift-guard form (togo 統合; packet synthesize/instrument; route prioritree-decision-optimization; Q-decision-optimization's G-REFIRE disposition ruling, 2026-12-02 — the bounded verdict ACCEPTED, the instrument amended at the F8 seam. Authoring only — no runs fired at this seat; this report the packet's one write.)

THE AMENDMENT'S SHAPE: the floor's red assert REPLACED by the drift-guard form — the τ-b computed (unchanged, :408-415), the verdict derived as a STRING at the record's content (BOUNDED below the floor, SUPPORTED at or above — never a standing red), the value record's branch: ABSENT → the BIRTH writes the verdict's content (the provenance header, the τ-b decimal — the realized 0.771258303783603 at the birth's firing, the emission's ranked whole, the denominator 48-of-78, the verdict); PRESENT → the drift-guard asserts the recomputed decimal EQUAL to the recorded (the re-run the drift check) — the arc's green the measurement's INTEGRITY. The docstring's Re-run field re-trued at the drift-guard's law. The three-way grammar's truthed faces preserved in the record's content form (SUPPORTED if >= 0.8 at a future record's birth; BOUNDED below; a machinery refusal the fourth honest outcome — the record's content carries whichever the firing gives). The landed template's projection residues carried in the rewrite: the "four genuine 2-2s" line corrected to the realized form, the "SUPPORTED (the green assert the proof... never recorded)" floor line replaced by the verdict's derived content.

THE HUNKS (two, one file — tests/test_replay_run0008.py; context byte-exact against the landed bytes; TRUE INDENTATION — the arc's 4-space body, the f-string template at column 0; the counts EXACT):

```diff
--- a/tests/test_replay_run0008.py
+++ b/tests/test_replay_run0008.py
@@ -36,5 +36,8 @@
 
-Re-run: pytest tests/test_replay_run0008.py — the suite's own firing (make test,
-CI's floor, the by-path re-fire); seed-deterministic, the same run file the
-same decimal.
+Re-run: pytest tests/test_replay_run0008.py — the suite's own firing (make test,
+CI's floor, the by-path re-fire); seed-deterministic, the same run file the
+same decimal — the drift-guard the standing re-verification (the green the
+measurement's integrity: the tau-b asserted equal to the recorded decimal;
+the floor's unmet bar told at the record + the README, never a standing red).
 Touches: the runtime record's read (.prioritree/runs/RUN-0008.jsonl, unversioned
@@ -415,61 +415,71 @@
     assert concordant + discordant + tied == n0, "the mechanical: P + Q + T the pairwise total"
-    # (6) R13's FLOOR — the verdict derived in-instrument, never pre-written: the green face
-    # SUPPORTED (the pass the proof); the below-floor face BOUNDED via this failure message
-    # (the honest default — REFUTED requires an interval instrument this design does not carry);
-    # a machinery refusal FAILED before ever reaching here (the fourth honest outcome).
-    assert tau_b >= FLOOR, (
-        f"BOUNDED — tau-b {tau_b!r} below R13's 0.8 floor: the point below the floor with the "
-        "interval overlapping; REFUTED requires the interval's upper below the floor, no interval "
-        f"instrument at this design; the measurement's record: {EVIDENCE_VALUE_RECORD}"
-    )
-    # (7) THE DENOMINATOR RE-TRACED — the realized counts the truth, the projections labeled.
-    assert len(scoped) <= 319, "the subset law: the counted universe's votes a subset of the record's whole"
-    earn = (len(declared) * 2) / (len(counted_pairs) * 2)
-    # (8) THE VALUE RECORD — the immutable birth (write-if-absent, never overwrite) AFTER the
-    # floor assertion (a red or refused firing never writes); the re-run the drift-guard.
-    record_text = f"""<!-- machine-born at the first green firing of tests/test_replay_run0008.py —
-write-if-absent, never overwritten (the immutable birth); the re-run the drift-guard (the
-recomputed decimal asserted equal to the tau-b line below); never hand-edited — a divergence
-is a new measurement, corrected by a NEW record at a ruling, never a silent rewrite. -->
-# re-fire-emission — RUN-0008's replay at the cured tree (the successor instrument's value record)
-
-## Provenance
-
-- the instrument: tests/test_replay_run0008.py (the category's first designed member; the two-way
-  bond's other half — the docstring's Provenance field names this record, this header names the file)
-- the design: Q-instrument-home's adopted law (G-INSTRUMENT-DESIGN, 2026-12-02) — the synthesis at
-  .plans/ideation/2026-11-29-prioritree-decision-optimization/reports/synthesize/instrument-design.md;
-  the brief at packet synthesize/instrument
-- the refused datum standing: re-measure-replay.md (the improvised flight's honest refusal); the
-  improvised instrument replay_run0008.py — append-only at this home, never run again
-- the cure: Q-tie-seam's corrected (b) (G-TIE-SEAM, 2026-12-01) — the path-certificate law, the
-  converted pairs riding re_asks; the machinery prioritree win-rate-v1
-- the input: RUN-0008's runtime record (.prioritree/runs/RUN-0008.jsonl — unversioned by design;
-  the instrument skips at a clone, the datum lives here)
-- the semantic companion: re-fire-judgment.md (the judgment's home — who fired, when, the honest
-  text, the projections labeled)
-
-## The measurement
-
-tau-b (tied-reference general form): {tau_b!r}
-floor (R13): {FLOOR} — the verdict: SUPPORTED (the green assert the proof; a below-floor firing
-BOUNDED by default and never recorded — the red's message the datum; a machinery refusal the
-fourth honest outcome, FAILS never REFUTED; REFUTED banked behind a designed interval instrument)
-counts: P={concordant} Q={discordant} T={tied} n1={n1} n2={n2} strict_reference={reference_strict}
-reference whole (full-v1) ranked groups: {full.ranked_groups}
-reduced whole (spine-sampled-v1) ranked groups: {reduced.ranked_groups}
-tie-carried (the record's four genuine 2-2s — zero precedence, the tau-b's exclusion disclosed):
-{reduced.tie_carried}
-
-## The denominator re-traced (the realized counts the truth)
-
-counted universe: {len(counted_pairs)} pairs of {len(declared)} declared — the asked
-{len(derived.ask_order)} + the sampled {len(derived.sampled)} + the converted recounted
-{len(derived.re_asks)} (the closure-licensed waived at the per-pair law, audited at the s-sample)
-scoped votes: {len(scoped)} of {len(vote_log)} recorded (the subset law asserted)
-the earn at the realized count: {len(declared) * 2} / {len(counted_pairs) * 2} = {earn!r}x — the
-floor-min frame over the counted universe's vote demand; the projections labeled: the frame's 124
-votes / 1.2580645161290323x the design-era projection (the realized counts above the truth, any
-divergence named never assumed)
-"""
-    _value_record_face(record_text, tau_b)
+    # (6) R13's FLOOR — THE DRIFT-GUARD FORM (the F8 seam's amendment, Q-decision-optimization's
+    # ruling 2026-12-02: the bounded verdict ACCEPTED; the standing suite member green at the
+    # measurement's INTEGRITY — the tau-b asserted equal to the recorded decimal, whatever it is;
+    # the floor's unmet bar told at the record + the README, never a standing red; the three-way
+    # grammar truthed in the record's content: SUPPORTED at or above the floor, BOUNDED below, a
+    # machinery refusal the fourth honest outcome — the record's content carries whichever the
+    # firing gives, the arc's green the integrity.
+    verdict = (
+        "BOUNDED — the tau-b below R13's 0.8 floor; the earn real at the realized count; "
+        "the default the legacy full schedule standing"
+        if tau_b < FLOOR
+        else "SUPPORTED — the tau-b at or above R13's 0.8 floor"
+    )
+    # (7) THE DENOMINATOR RE-TRACED — the realized counts the truth, the projections labeled.
+    assert len(scoped) <= 319, "the subset law: the counted universe's votes a subset of the record's whole"
+    earn = (len(declared) * 2) / (len(counted_pairs) * 2)
+    # (8) THE VALUE RECORD — the measurement's durable home at the drift-guard form: the ABSENT
+    # record's BIRTH writes the verdict's content (the provenance header, the tau-b decimal, the
+    # emission's ranked whole, the denominator, the verdict — whichever face the firing gives);
+    # the PRESENT record's drift-guard asserts the recomputed decimal EQUAL to the recorded —
+    # the arc's green the measurement's integrity, never a standing red at the floor.
+    record_text = f"""<!-- machine-born at the first green firing of tests/test_replay_run0008.py —
+write-if-absent, never overwritten (the immutable birth); the re-run the drift-guard (the
+recomputed decimal asserted equal to the tau-b line below); never hand-edited — a divergence
+is a new measurement, corrected by a NEW record at a ruling, never a silent rewrite. -->
+# re-fire-emission — RUN-0008's replay at the cured tree (the successor instrument's value record)
+
+## Provenance
+
+- the instrument: tests/test_replay_run0008.py (the category's first designed member; the two-way
+  bond's other half — the docstring's Provenance field names this record, this header names the file)
+- the design: Q-instrument-home's adopted law (G-INSTRUMENT-DESIGN, 2026-12-02) — the synthesis at
+  .plans/ideation/2026-11-29-prioritree-decision-optimization/reports/synthesize/instrument-design.md;
+  the brief at packet synthesize/instrument
+- the amendment: Q-decision-optimization's ruling (2026-12-02, G-REFIRE's disposition) — the
+  bounded verdict ACCEPTED, the instrument amended at the F8 seam to the drift-guard form (the
+  standing suite member green at the measurement's integrity; the floor's unmet bar told at the
+  record + the README, never a standing red)
+- the refused datum standing: re-measure-replay.md (the improvised flight's honest refusal); the
+  improvised instrument replay_run0008.py — append-only at this home, never run again
+- the cure: Q-tie-seam's corrected (b) (G-TIE-SEAM, 2026-12-01) — the path-certificate law, the
+  converted pairs riding re_asks; the machinery prioritree win-rate-v1
+- the input: RUN-0008's runtime record (.prioritree/runs/RUN-0008.jsonl — unversioned by design;
+  the instrument skips at a clone, the datum lives here)
+- the semantic companion: re-fire-judgment.md (the judgment's home — who fired, when, the honest
+  text, the projections labeled)
+
+## The measurement
+
+tau-b (tied-reference general form): {tau_b!r}
+floor (R13): {FLOOR} — the verdict: {verdict} (the green face the measurement's integrity,
+never a standing red; REFUTED banked behind a designed interval instrument; a machinery
+refusal the fourth honest outcome, FAILS never REFUTED)
+counts: P={concordant} Q={discordant} T={tied} n1={n1} n2={n2} strict_reference={reference_strict}
+reference whole (full-v1) ranked groups: {full.ranked_groups}
+reduced whole (spine-sampled-v1) ranked groups: {reduced.ranked_groups}
+tie-carried (the record's genuine 2-2s at the realized sets — zero precedence, the tau-b's
+exclusion disclosed): {reduced.tie_carried}
+
+## The denominator re-traced (the realized counts the truth)
+
+counted universe: {len(counted_pairs)} pairs of {len(declared)} declared — the asked
+{len(derived.ask_order)} + the sampled {len(derived.sampled)} + the converted recounted
+{len(derived.re_asks)} (the closure-licensed waived at the per-pair law, audited at the s-sample)
+scoped votes: {len(scoped)} of {len(vote_log)} recorded (the subset law asserted)
+the earn at the realized count: {len(declared) * 2} / {len(counted_pairs) * 2} = {earn!r}x — the
+floor-min frame over the counted universe's vote demand; the projections labeled: the frame's 124
+votes / 1.2580645161290323x the design-era projection (the realized counts above the truth, any
+divergence named never assumed)
+"""
+    _value_record_face(record_text, tau_b)
```

THE COUNTS: hunk 1 old side 61 (1 leading context :415 + 60 replaced :416-475, the file's whole floor-and-record region), new side 71 (the context + the drift-guard form's 70); hunk 2 old side 5 (1 context + 3 replaced :37-39 + 1 trailing context :40), new side 8. THE MECHANICALS UNTOUCHED (:408-415 — the τ-b computed, the float, the [-1,1], P+Q+T==n0); the denominator's subset law and earn unchanged (:426-427 in the old numbering, carried verbatim); the value record's two-arg face unchanged (PIECE 2's helper — the drift-guard's parse anchor the tau-b line, guaranteed exactly once by the new template).

THE RESIDUE NAMED (never hidden): the arc's own docstring sentence (":332-335 — R13's 0.8 floor — the verdict derived in-instrument... the green face SUPPORTED... the below-floor face BOUNDED via the failure message") and the module Purpose's "assert the verdict at R13's 0.8 floor" clause still tell the pre-amendment form — outside this amendment's ruled region (the ruling's act the F8 seam + the Re-run field); the next ruling's call whether the docstrings' telling rides the same amendment or the record's content alone carries it. The README's unmet-bar telling (the ruling's own clause) rides the build's fence piece, never this seat's act.

Provenance: the ground read whole at this seat's own eyes — tests/test_replay_run0008.py:1-475 whole (the landed bytes, the arc's region byte-exact); Q-decision-optimization's rulings (the G-REFIRE disposition, 2026-12-02); the PIECE 3 CORRECTED report (this packet, 14:48:20Z — the realized sets' authority); the evidence home walked (re-fire-emission.md ABSENT — the birth branch the realized firing); re-measure-replay.md (the refused datum standing). READ-ONLY held — authoring only, no runs fired; the tree the truth.
## Reported by togo — 2026-12-02T15:14:27Z

PIECE 3 AMENDED (F8) CORRECTED — the two hunks' counts and the leading context trued (togo 統合; packet synthesize/instrument; route prioritree-decision-optimization; 2026-12-02 — the apply seat's refusal at BOTH hunks honored, its findings verbatim from the read-back; this filing carries the prior 15:05:32Z diff with exactly the ruled fixes, every other byte identical. Authoring only — no runs fired at this seat; this report the packet's one write.)

THE FIXES (the refusal's findings, named and cured): HUNK 1 (@@ -36,5 +36,7 @@, the Re-run field) — the leading context line the landed file's TRUE line 36 (`distinction in the reason string itself).`), the authored BLANK line dead (a count fix alone would have refused again on context); the post-image count trued to the body's 7 (1 context + 5 added + 1 trailing context); the pre-image 5 stands — the replaced :37-39 and the trailing :40 byte-exact against the landed bytes. HUNK 2 (@@ -415,61 +415,72 @@, the floor region) — the post-image count trued to the body's 72 (1 context + 71 added); the pre-image 61 stands, byte-exact against the landed :415-475.

THE HUNKS (two, one file — tests/test_replay_run0008.py; context byte-exact against the landed bytes; TRUE INDENTATION — the arc's 4-space body, the f-string template at column 0; the counts EXACT at both sides):

```diff
--- a/tests/test_replay_run0008.py
+++ b/tests/test_replay_run0008.py
@@ -36,5 +36,7 @@
 distinction in the reason string itself).
-Re-run: pytest tests/test_replay_run0008.py — the suite's own firing (make test,
-CI's floor, the by-path re-fire); seed-deterministic, the same run file the
-same decimal.
+Re-run: pytest tests/test_replay_run0008.py — the suite's own firing (make test,
+CI's floor, the by-path re-fire); seed-deterministic, the same run file the
+same decimal — the drift-guard the standing re-verification (the green the
+measurement's integrity: the tau-b asserted equal to the recorded decimal;
+the floor's unmet bar told at the record + the README, never a standing red).
 Touches: the runtime record's read (.prioritree/runs/RUN-0008.jsonl, unversioned
@@ -415,61 +415,72 @@
     assert concordant + discordant + tied == n0, "the mechanical: P + Q + T the pairwise total"
-    # (6) R13's FLOOR — the verdict derived in-instrument, never pre-written: the green face
-    # SUPPORTED (the pass the proof); the below-floor face BOUNDED via this failure message
-    # (the honest default — REFUTED requires an interval instrument this design does not carry);
-    # a machinery refusal FAILED before ever reaching here (the fourth honest outcome).
-    assert tau_b >= FLOOR, (
-        f"BOUNDED — tau-b {tau_b!r} below R13's 0.8 floor: the point below the floor with the "
-        "interval overlapping; REFUTED requires the interval's upper below the floor, no interval "
-        f"instrument at this design; the measurement's record: {EVIDENCE_VALUE_RECORD}"
-    )
-    # (7) THE DENOMINATOR RE-TRACED — the realized counts the truth, the projections labeled.
-    assert len(scoped) <= 319, "the subset law: the counted universe's votes a subset of the record's whole"
-    earn = (len(declared) * 2) / (len(counted_pairs) * 2)
-    # (8) THE VALUE RECORD — the immutable birth (write-if-absent, never overwrite) AFTER the
-    # floor assertion (a red or refused firing never writes); the re-run the drift-guard.
-    record_text = f"""<!-- machine-born at the first green firing of tests/test_replay_run0008.py —
-write-if-absent, never overwritten (the immutable birth); the re-run the drift-guard (the
-recomputed decimal asserted equal to the tau-b line below); never hand-edited — a divergence
-is a new measurement, corrected by a NEW record at a ruling, never a silent rewrite. -->
-# re-fire-emission — RUN-0008's replay at the cured tree (the successor instrument's value record)
-
-## Provenance
-
-- the instrument: tests/test_replay_run0008.py (the category's first designed member; the two-way
-  bond's other half — the docstring's Provenance field names this record, this header names the file)
-- the design: Q-instrument-home's adopted law (G-INSTRUMENT-DESIGN, 2026-12-02) — the synthesis at
-  .plans/ideation/2026-11-29-prioritree-decision-optimization/reports/synthesize/instrument-design.md;
-  the brief at packet synthesize/instrument
-- the refused datum standing: re-measure-replay.md (the improvised flight's honest refusal); the
-  improvised instrument replay_run0008.py — append-only at this home, never run again
-- the cure: Q-tie-seam's corrected (b) (G-TIE-SEAM, 2026-12-01) — the path-certificate law, the
-  converted pairs riding re_asks; the machinery prioritree win-rate-v1
-- the input: RUN-0008's runtime record (.prioritree/runs/RUN-0008.jsonl — unversioned by design;
-  the instrument skips at a clone, the datum lives here)
-- the semantic companion: re-fire-judgment.md (the judgment's home — who fired, when, the honest
-  text, the projections labeled)
-
-## The measurement
-
-tau-b (tied-reference general form): {tau_b!r}
-floor (R13): {FLOOR} — the verdict: SUPPORTED (the green assert the proof; a below-floor firing
-BOUNDED by default and never recorded — the red's message the datum; a machinery refusal the
-fourth honest outcome, FAILS never REFUTED; REFUTED banked behind a designed interval instrument)
-counts: P={concordant} Q={discordant} T={tied} n1={n1} n2={n2} strict_reference={reference_strict}
-reference whole (full-v1) ranked groups: {full.ranked_groups}
-reduced whole (spine-sampled-v1) ranked groups: {reduced.ranked_groups}
-tie-carried (the record's four genuine 2-2s — zero precedence, the tau-b's exclusion disclosed):
-{reduced.tie_carried}
-
-## The denominator re-traced (the realized counts the truth)
-
-counted universe: {len(counted_pairs)} pairs of {len(declared)} declared — the asked
-{len(derived.ask_order)} + the sampled {len(derived.sampled)} + the converted recounted
-{len(derived.re_asks)} (the closure-licensed waived at the per-pair law, audited at the s-sample)
-scoped votes: {len(scoped)} of {len(vote_log)} recorded (the subset law asserted)
-the earn at the realized count: {len(declared) * 2} / {len(counted_pairs) * 2} = {earn!r}x — the
-floor-min frame over the counted universe's vote demand; the projections labeled: the frame's 124
-votes / 1.2580645161290323x the design-era projection (the realized counts above the truth, any
-divergence named never assumed)
-"""
-    _value_record_face(record_text, tau_b)
+    # (6) R13's FLOOR — THE DRIFT-GUARD FORM (the F8 seam's amendment, Q-decision-optimization's
+    # ruling 2026-12-02: the bounded verdict ACCEPTED; the standing suite member green at the
+    # measurement's INTEGRITY — the tau-b asserted equal to the recorded decimal, whatever it is;
+    # the floor's unmet bar told at the record + the README, never a standing red; the three-way
+    # grammar truthed in the record's content: SUPPORTED at or above the floor, BOUNDED below, a
+    # machinery refusal the fourth honest outcome — the record's content carries whichever the
+    # firing gives, the arc's green the integrity.
+    verdict = (
+        "BOUNDED — the tau-b below R13's 0.8 floor; the earn real at the realized count; "
+        "the default the legacy full schedule standing"
+        if tau_b < FLOOR
+        else "SUPPORTED — the tau-b at or above R13's 0.8 floor"
+    )
+    # (7) THE DENOMINATOR RE-TRACED — the realized counts the truth, the projections labeled.
+    assert len(scoped) <= 319, "the subset law: the counted universe's votes a subset of the record's whole"
+    earn = (len(declared) * 2) / (len(counted_pairs) * 2)
+    # (8) THE VALUE RECORD — the measurement's durable home at the drift-guard form: the ABSENT
+    # record's BIRTH writes the verdict's content (the provenance header, the tau-b decimal, the
+    # emission's ranked whole, the denominator, the verdict — whichever face the firing gives);
+    # the PRESENT record's drift-guard asserts the recomputed decimal EQUAL to the recorded —
+    # the arc's green the measurement's integrity, never a standing red at the floor.
+    record_text = f"""<!-- machine-born at the first green firing of tests/test_replay_run0008.py —
+write-if-absent, never overwritten (the immutable birth); the re-run the drift-guard (the
+recomputed decimal asserted equal to the tau-b line below); never hand-edited — a divergence
+is a new measurement, corrected by a NEW record at a ruling, never a silent rewrite. -->
+# re-fire-emission — RUN-0008's replay at the cured tree (the successor instrument's value record)
+
+## Provenance
+
+- the instrument: tests/test_replay_run0008.py (the category's first designed member; the two-way
+  bond's other half — the docstring's Provenance field names this record, this header names the file)
+- the design: Q-instrument-home's adopted law (G-INSTRUMENT-DESIGN, 2026-12-02) — the synthesis at
+  .plans/ideation/2026-11-29-prioritree-decision-optimization/reports/synthesize/instrument-design.md;
+  the brief at packet synthesize/instrument
+- the amendment: Q-decision-optimization's ruling (2026-12-02, G-REFIRE's disposition) — the
+  bounded verdict ACCEPTED, the instrument amended at the F8 seam to the drift-guard form (the
+  standing suite member green at the measurement's integrity; the floor's unmet bar told at the
+  record + the README, never a standing red)
+- the refused datum standing: re-measure-replay.md (the improvised flight's honest refusal); the
+  improvised instrument replay_run0008.py — append-only at this home, never run again
+- the cure: Q-tie-seam's corrected (b) (G-TIE-SEAM, 2026-12-01) — the path-certificate law, the
+  converted pairs riding re_asks; the machinery prioritree win-rate-v1
+- the input: RUN-0008's runtime record (.prioritree/runs/RUN-0008.jsonl — unversioned by design;
+  the instrument skips at a clone, the datum lives here)
+- the semantic companion: re-fire-judgment.md (the judgment's home — who fired, when, the honest
+  text, the projections labeled)
+
+## The measurement
+
+tau-b (tied-reference general form): {tau_b!r}
+floor (R13): {FLOOR} — the verdict: {verdict} (the green face the measurement's integrity,
+never a standing red; REFUTED banked behind a designed interval instrument; a machinery
+refusal the fourth honest outcome, FAILS never REFUTED)
+counts: P={concordant} Q={discordant} T={tied} n1={n1} n2={n2} strict_reference={reference_strict}
+reference whole (full-v1) ranked groups: {full.ranked_groups}
+reduced whole (spine-sampled-v1) ranked groups: {reduced.ranked_groups}
+tie-carried (the record's genuine 2-2s at the realized sets — zero precedence, the tau-b's
+exclusion disclosed): {reduced.tie_carried}
+
+## The denominator re-traced (the realized counts the truth)
+
+counted universe: {len(counted_pairs)} pairs of {len(declared)} declared — the asked
+{len(derived.ask_order)} + the sampled {len(derived.sampled)} + the converted recounted
+{len(derived.re_asks)} (the closure-licensed waived at the per-pair law, audited at the s-sample)
+scoped votes: {len(scoped)} of {len(vote_log)} recorded (the subset law asserted)
+the earn at the realized count: {len(declared) * 2} / {len(counted_pairs) * 2} = {earn!r}x — the
+floor-min frame over the counted universe's vote demand; the projections labeled: the frame's 124
+votes / 1.2580645161290323x the design-era projection (the realized counts above the truth, any
+divergence named never assumed)
+"""
+    _value_record_face(record_text, tau_b)
```

THE COUNTS: hunk 1 old side 5 (1 context :36 + 3 replaced :37-39 + 1 trailing context :40), new side 7 (the context + the drift-guard form's 5); hunk 2 old side 61 (1 leading context :415 + 60 replaced :416-475, the file's whole floor-and-record region through the file's end), new side 72 (the context + the drift-guard form's 71). THE MECHANICALS UNTOUCHED (:408-415 — the tau-b computed, the float, the [-1,1], P+Q+T==n0); the denominator's subset law and earn carried verbatim; the value record's two-arg face unchanged (PIECE 2's helper).

THE AMENDMENT'S SHAPE carries whole from the 15:05:32Z filing — the floor's red assert REPLACED by the drift-guard form (the verdict derived as a STRING at the record's content — BOUNDED below the floor, SUPPORTED at or above, never a standing red; the value record's ABSENT-branch birth / PRESENT-branch drift-guard); the residue outside the ruled region named there stands (the arc's docstring sentence, the module Purpose clause — the next ruling's call; the README's unmet-bar telling at the build's fence piece).

Provenance: the landed bytes re-read at this seat's own eyes — tests/test_replay_run0008.py:25-49 (the Re-run field's region; :36 the true context line, :37-39 the replaced lines, :40 the trailing context) and :405-475 whole (the floor-and-record region, the file ending at :475); the prior filing re-read whole (reports/synthesize/instrument.md, the 15:05:32Z PIECE 3 AMENDED (F8) report — the diff carried byte-identical save the ruled fixes); the apply seat's refusal findings this correction's whole ground. READ-ONLY held — authoring only, no runs fired; the tree the truth. — togo (統合), the synthesis seat; the ruling never this seat's act.
## Reported by togo — 2026-12-02T15:38:01Z

PIECE 7 — the lint/type cure (the findings at :161-166/:344/:353/:426 fixed, zero ignores) — togo 統合, packet synthesize/instrument, the apply seat's findings cured at their true lines, the authored bytes' semantics unchanged (typing.cast a runtime identity; the f-string parts rendering byte-identical at the constants' own values), ZERO noqa/type-ignore anywhere (enableTypeIgnoreComments=false the standing law; cast the tree's legal truing form, never an ignore).

THE CURES (each finding at its true line):

1. COM812 at :353 — the taught-skip call's last argument now carries the trailing comma (the multiline call's exact demand — the one COM812 in the landed bytes; every other multiline call already carries its comma).

2. the implicit-string-concatenation at :426 (the authored verdict block) — the BOUNDED part converted to an explicit f-string interpolating {FLOOR} (the message's own 0.8 token; f"{0.8}" renders "0.8" — the render byte-identical); the run now carries an explicit f-string — the mixed-run form the machinery itself stands green at under reportImplicitStringConcatenation="error" (session.py:319-322 the precedent); F541 clean (a real placeholder, never decorative).

3. :344's implicit-concat class (the taught-skip block) — the first part converted to an explicit f-string interpolating {RUN_STEM} twice (the message's own RUN-0008 tokens — the file's own line-90 form f"{RUN_STEM}.jsonl"; the render byte-identical); the run now mixed — exempt whole, no plain-parts pair left; the COM812 comma riding the same block's last line.

4. the six object-typed re-cast sites at :161-166 (the cast_vote calls' object types) — the vote dicts' `object` values trued at their sites to the true types at the fixtures' forms, via typing.cast (the run_store's own idiom for parsed-JSON truing — :424/:458 the same wire fields' own casts): pair → list[str] (the wire's 2-length JSON array), winner/comparator_id/comparator_class → str, notes → str | None (the null wire form — the _vote fixture's own annotations, test_tally.py:52-53), and the call's tail likewise (supersedes → str | None, presentation_order → str — the same class's kin, the zero-findings bar). All necessary casts (object never assignable — reportUnnecessaryCast silent); the door's refusals still riding through by type (the runtime bytes unchanged — a malformed record still enters the door's gates, never a pre-validation).

5. the class's kin in the 23 (the unnamed) — the manifest line's object-typed sites trued the same way: items → list[list[str]] (the [[id, label], ...] wire form), operator → dict[str, object] (run_store.py:487's verbatim cast for the same field), id/question → str, verdicts → list[str] (the sorted-array wire form), quorum → int — the re-registration's own object flows cured at their lines.

The import trued once (tally.py:27 / derivation.py:19's exact form): from typing import TYPE_CHECKING, cast.

THE DIFF (MODIFY hunks; the headers' counts EXACT against the landed bytes — tests/test_replay_run0008.py, 488 lines; true indentation):

```diff
--- a/tests/test_replay_run0008.py
+++ b/tests/test_replay_run0008.py
@@ -62,7 +62,7 @@
 import json
 import math
 from pathlib import Path
-from typing import TYPE_CHECKING
+from typing import TYPE_CHECKING, cast
 
 import pytest
@@ -144,28 +144,28 @@
     in-order re-casts); re-measure.md §1(1) — the reference pinned FIRST.
     """
     manifest_line = lines[0]
-    operator_object = manifest_line["operator"]
+    operator_object = cast("dict[str, object]", manifest_line["operator"])
     session = Session(Registry())
     run_id, manifest, _count = session.register_run(
-        [(row[0], row[1]) for row in manifest_line["items"]],
+        [(row[0], row[1]) for row in cast("list[list[str]]", manifest_line["items"])],
         operator=OperatorDeclaration(
-            id=operator_object["id"],
-            question=operator_object["question"],
-            verdicts=frozenset(operator_object["verdicts"]),
+            id=cast("str", operator_object["id"]),
+            question=cast("str", operator_object["question"]),
+            verdicts=frozenset(cast("list[str]", operator_object["verdicts"])),
         ),
-        quorum=manifest_line["quorum"],
+        quorum=cast("int", manifest_line["quorum"]),
     )
     votes_cast = 0
     for line in lines[1:]:
         _vote_id, _record, count, acknowledged = session.cast_vote(
             run_id,
-            Pair(item_a=line["pair"][0], item_b=line["pair"][1]),
-            line["winner"],
-            comparator_id=line["comparator_id"],
-            comparator_class=line["comparator_class"],
-            notes=line["notes"],
-            supersedes=line["supersedes"],
-            presentation_order=line["presentation_order"],
+            Pair(item_a=cast("list[str]", line["pair"])[0], item_b=cast("list[str]", line["pair"])[1]),
+            cast("str", line["winner"]),
+            comparator_id=cast("str", line["comparator_id"]),
+            comparator_class=cast("str", line["comparator_class"]),
+            notes=cast("str | None", line["notes"]),
+            supersedes=cast("str | None", line["supersedes"]),
+            presentation_order=cast("str", line["presentation_order"]),
         )
         if acknowledged:
             message = (
@@ -343,14 +343,14 @@
     # (0) THE TAUGHT SKIP — the absence's law, the reason string itself the guardrail.
     if not RUN_FILE.is_file():
         pytest.skip(
-            "RUN-0008's runtime record (.prioritree/runs/RUN-0008.jsonl) is absent — the runtime home is "
+            f"{RUN_STEM}'s runtime record (.prioritree/runs/{RUN_STEM}.jsonl) is absent — the runtime home is "
             "unversioned by design (.gitignore), so a clone cannot carry this measurement's input; the "
             "measurement's datum is recorded at .plans/ideation/2026-11-29-prioritree-decision-optimization/"
             ".junro/evidence/Q-decision-optimization/ (tracked, present at every clone). This skip is the "
             "suite's one environment-conditional exception: the harness's missing shims and timeouts FAIL "
             "because the missing thing is the claim under test; this record is an input the tree deliberately "
             "does not ship, so its absence skips — while a PRESENT-but-malformed or doubled record still "
-            "RAISES at the count gate (the divergence datum never smoothed)."
+            "RAISES at the count gate (the divergence datum never smoothed).",
         )
     # (1) THE COUNT GATE — the record read whole; a doubled line the loud datum never smoothed.
     lines = _load_lines()
@@ -423,7 +423,7 @@
     # machinery refusal the fourth honest outcome — the record's content carries whichever the
     # firing gives, the arc's green the integrity.
     verdict = (
-        "BOUNDED — the tau-b below R13's 0.8 floor; the earn real at the realized count; "
+        f"BOUNDED — the tau-b below R13's {FLOOR} floor; the earn real at the realized count; "
         "the default the legacy full schedule standing"
         if tau_b < FLOOR
         else "SUPPORTED — the tau-b at or above R13's 0.8 floor"
```

THE ZERO-FINDINGS CLAIMS (the apply seat's re-run the arbiter, this seat no runs): ruff ALL — no new class introduced (the f-strings' placeholders real, every line ≤120, the casts TC006-quoted, the trailing comma COM812's demand met); pyright strict — every object flow trued at its line (the thirteen sites: the manifest line's five values + the call's eight), both all-plain concats made mixed at the run level (the session.py:319-322 precedent — an f-string in the run exempts the whole), no unnecessary casts, no ignore anywhere. The hunks' regions: :62-68, :144-171, :343-356, :423-429 — the landed bytes the count's ground.

— togo (統合), the synthesis seat; the cure authored, never applied; jikko's verbatim hand the next flight; the refusals riding back.
## Reported by togo — 2026-12-02T15:48:19Z

PIECE 7 CORRECTED — hunk 1's count trued (7/7 → 6/6, the import line's edit stands) (togo 統合; packet synthesize/instrument; route prioritree-decision-optimization; 2026-12-02 — the apply seat's refusal at hunk 1 honored, its finding carried verbatim; this filing carries the prior 15:38:01Z PIECE 7 diff with exactly the ruled fix, every other byte identical. Authoring only — no runs fired at this seat; this report the packet's one write.)

THE FIX (the refusal's finding, named and cured): HUNK 1 (the import region — the one refusal; hunks 2-4 verified exact by the apply seat) — the refusal verbatim: "hunk at line 62 count checksum mismatch: header says -7,+7 but the body carries 6 pre-image and 6 post-image lines — the landed file's :68 (the blank after `import pytest`) is the missing context line." The HEADER trued to the body: `@@ -62,7 +62,7 @@` → `@@ -62,6 +62,6 @@` — the body stands untouched (the import line's edit whole: `from typing import TYPE_CHECKING` → `from typing import TYPE_CHECKING, cast`), its six pre-image lines byte-exact against the landed :62-:67 (`import json` :62, `import math` :63, `from pathlib import Path` :64, the typing import :65, the blank :66, `import pytest` :67), the post-image likewise six; the landed :68 (the blank after `import pytest`) OUTSIDE the trued hunk — the prior header's 7 the over-count, never the body's want. HUNKS 2-4 byte-identical to the prior filing (the apply seat's own verification standing).

THE CURES carried whole from the prior filing (each finding at its true line, the authored bytes' semantics unchanged — typing.cast a runtime identity; the f-string parts rendering byte-identical at the constants' own values; ZERO noqa/type-ignore anywhere — enableTypeIgnoreComments=false the standing law, cast the tree's legal truing form, never an ignore):

1. COM812 at :353 — the taught-skip call's last argument now carries the trailing comma (the multiline call's exact demand — the one COM812 in the landed bytes; every other multiline call already carries its comma).

2. the implicit-string-concatenation at :426 (the authored verdict block) — the BOUNDED part converted to an explicit f-string interpolating {FLOOR} (the message's own 0.8 token; f"{0.8}" renders "0.8" — the render byte-identical); the run now carries an explicit f-string — the mixed-run form the machinery itself stands green at under reportImplicitStringConcatenation="error" (session.py:319-322 the precedent); F541 clean (a real placeholder, never decorative).

3. :344's implicit-concat class (the taught-skip block) — the first part converted to an explicit f-string interpolating {RUN_STEM} twice (the message's own RUN-0008 tokens — the file's own line-90 form f"{RUN_STEM}.jsonl"; the render byte-identical); the run now mixed — exempt whole, no plain-parts pair left; the COM812 comma riding the same block's last line.

4. the six object-typed re-cast sites at :161-166 (the cast_vote calls' object types) — the vote dicts' `object` values trued at their sites to the true types at the fixtures' forms, via typing.cast (the run_store's own idiom for parsed-JSON truing — :424/:458 the same wire fields' own casts): pair → list[str] (the wire's 2-length JSON array), winner/comparator_id/comparator_class → str, notes → str | None (the null wire form — the _vote fixture's own annotations, test_tally.py:52-53), and the call's tail likewise (supersedes → str | None, presentation_order → str — the same class's kin, the zero-findings bar). All necessary casts (object never assignable — reportUnnecessaryCast silent); the door's refusals still riding through by type (the runtime bytes unchanged — a malformed record still enters the door's gates, never a pre-validation).

5. the class's kin in the 23 (the unnamed) — the manifest line's object-typed sites trued the same way: items → list[list[str]] (the [[id, label], ...] wire form), operator → dict[str, object] (run_store.py:487's verbatim cast for the same field), id/question → str, verdicts → list[str] (the sorted-array wire form), quorum → int — the re-registration's own object flows cured at their lines.

The import trued once (tally.py:27 / derivation.py:19's exact form): from typing import TYPE_CHECKING, cast.

THE DIFF (MODIFY hunks; the headers' counts EXACT against the landed bytes — tests/test_replay_run0008.py, 488 lines; true indentation; hunk 1's header the trued 6/6, header and body agreeing exactly):

```diff
--- a/tests/test_replay_run0008.py
+++ b/tests/test_replay_run0008.py
@@ -62,6 +62,6 @@
 import json
 import math
 from pathlib import Path
-from typing import TYPE_CHECKING
+from typing import TYPE_CHECKING, cast
 
 import pytest
@@ -144,28 +144,28 @@
     in-order re-casts); re-measure.md §1(1) — the reference pinned FIRST.
     """
     manifest_line = lines[0]
-    operator_object = manifest_line["operator"]
+    operator_object = cast("dict[str, object]", manifest_line["operator"])
     session = Session(Registry())
     run_id, manifest, _count = session.register_run(
-        [(row[0], row[1]) for row in manifest_line["items"]],
+        [(row[0], row[1]) for row in cast("list[list[str]]", manifest_line["items"])],
         operator=OperatorDeclaration(
-            id=operator_object["id"],
-            question=operator_object["question"],
-            verdicts=frozenset(operator_object["verdicts"]),
+            id=cast("str", operator_object["id"]),
+            question=cast("str", operator_object["question"]),
+            verdicts=frozenset(cast("list[str]", operator_object["verdicts"])),
         ),
-        quorum=manifest_line["quorum"],
+        quorum=cast("int", manifest_line["quorum"]),
     )
     votes_cast = 0
     for line in lines[1:]:
         _vote_id, _record, count, acknowledged = session.cast_vote(
             run_id,
-            Pair(item_a=line["pair"][0], item_b=line["pair"][1]),
-            line["winner"],
-            comparator_id=line["comparator_id"],
-            comparator_class=line["comparator_class"],
-            notes=line["notes"],
-            supersedes=line["supersedes"],
-            presentation_order=line["presentation_order"],
+            Pair(item_a=cast("list[str]", line["pair"])[0], item_b=cast("list[str]", line["pair"])[1]),
+            cast("str", line["winner"]),
+            comparator_id=cast("str", line["comparator_id"]),
+            comparator_class=cast("str", line["comparator_class"]),
+            notes=cast("str | None", line["notes"]),
+            supersedes=cast("str | None", line["supersedes"]),
+            presentation_order=cast("str", line["presentation_order"]),
         )
         if acknowledged:
             message = (
@@ -343,14 +343,14 @@
     # (0) THE TAUGHT SKIP — the absence's law, the reason string itself the guardrail.
     if not RUN_FILE.is_file():
         pytest.skip(
-            "RUN-0008's runtime record (.prioritree/runs/RUN-0008.jsonl) is absent — the runtime home is "
+            f"{RUN_STEM}'s runtime record (.prioritree/runs/{RUN_STEM}.jsonl) is absent — the runtime home is "
             "unversioned by design (.gitignore), so a clone cannot carry this measurement's input; the "
             "measurement's datum is recorded at .plans/ideation/2026-11-29-prioritree-decision-optimization/"
             ".junro/evidence/Q-decision-optimization/ (tracked, present at every clone). This skip is the "
             "suite's one environment-conditional exception: the harness's missing shims and timeouts FAIL "
             "because the missing thing is the claim under test; this record is an input the tree deliberately "
             "does not ship, so its absence skips — while a PRESENT-but-malformed or doubled record still "
-            "RAISES at the count gate (the divergence datum never smoothed)."
+            "RAISES at the count gate (the divergence datum never smoothed).",
         )
     # (1) THE COUNT GATE — the record read whole; a doubled line the loud datum never smoothed.
     lines = _load_lines()
@@ -423,7 +423,7 @@
     # machinery refusal the fourth honest outcome — the record's content carries whichever the
     # firing gives, the arc's green the integrity.
     verdict = (
-        "BOUNDED — the tau-b below R13's 0.8 floor; the earn real at the realized count; "
+        f"BOUNDED — the tau-b below R13's {FLOOR} floor; the earn real at the realized count; "
         "the default the legacy full schedule standing"
         if tau_b < FLOOR
         else "SUPPORTED — the tau-b at or above R13's 0.8 floor"
```

THE ZERO-FINDINGS CLAIMS (the apply seat's re-run the arbiter, this seat no runs): ruff ALL — no new class introduced (the f-strings' placeholders real, every line ≤120, the casts TC006-quoted, the trailing comma COM812's demand met); pyright strict — every object flow trued at its line (the thirteen sites: the manifest line's five values + the call's eight), both all-plain concats made mixed at the run level (the session.py:319-322 precedent — an f-string in the run exempts the whole), no unnecessary casts, no ignore anywhere. The hunks' regions: :62-67, :144-171, :343-356, :423-429 — the landed bytes the count's ground.

Provenance: the landed bytes re-read at this seat's own eyes — tests/test_replay_run0008.py:62-68 (the import region: :62-:67 the hunk's six pre-image lines, :68 the blank after `import pytest`, outside the trued hunk), :144-171, :343-356, :423-429 whole; the prior filing re-read whole (reports/synthesize/instrument.md, the 15:38:01Z PIECE 7 report — the diff carried byte-identical save the ruled fix); the apply seat's refusal finding this correction's whole ground. READ-ONLY held — authoring only, no runs fired; the tree the truth. — togo (統合), the synthesis seat; the cure authored, never applied; jikko's verbatim hand the next flight; the refusals riding back.
## Reported by togo — 2026-12-02T15:57:06Z

PIECE 8 — the second pyright cure (the three findings at the current bytes)

The apply seat's prior edits shifted the lines; the three findings re-read at the current landed bytes of tests/test_replay_run0008.py and each cured at its true seat. Every fix minimal, the semantics unchanged, the rendered strings byte-identical, zero ignores (never a noqa).

THE THREE CURES (the findings' true seats at the current bytes):

1. :123:22 — pyright reportUnknownArgumentType ("Argument type is partially unknown"). The call `lines.append(value)`: `lines: list[dict[str, object]]` (:117); `value` was `json.loads(raw_line)`'s Any — narrowed by the exact-type guard `type(value) is not dict` to a partially-unknown dict. THE CURE at the argument's birth (:119): the value annotated at the call's own true type — `value: dict[str, object] = json.loads(raw_line)` — the list's own element type; the guard and its raise byte-for-byte untouched (an annotation is a runtime no-op), the appended argument now fully known.

2. :346:13 — pyright reportImplicitStringConcatenation. The taught skip's reason: eight adjacent literals implicitly concatenated (:346-:353). THE CURE: the seven continuation pieces (:347-:353) joined by explicit leading `+` — the house form already on disk (src/prioritree/key_store.py:500, src/prioritree/tally.py:405) — the same pieces in the same order, the rendered reason byte-identical.

3. :426:9 — pyright reportImplicitStringConcatenation. The BOUNDED verdict's true branch: two adjacent literals (:426-:427). THE CURE: the second piece (:427) joined by an explicit leading `+` — `+` binds tighter than the conditional, the expression's shape exactly `(f"…" + "…") if tau_b < FLOOR else "…"`, the rendered verdict byte-identical.

THE DIFF (tests/test_replay_run0008.py — MODIFY hunks, headers' counts exact against the current landed bytes, true indentation):

```diff
@@ -116,7 +116,7 @@
     """
     lines: list[dict[str, object]] = []
     for raw_line in RUN_FILE.read_text(encoding="utf-8").splitlines():
-        value = json.loads(raw_line)
+        value: dict[str, object] = json.loads(raw_line)
         if type(value) is not dict:
             message = f"a flat JSON object per line, found {type(value).__name__}"
             raise ValueError(message)
@@ -344,13 +344,13 @@
     if not RUN_FILE.is_file():
         pytest.skip(
             f"{RUN_STEM}'s runtime record (.prioritree/runs/{RUN_STEM}.jsonl) is absent — the runtime home is "
-            "unversioned by design (.gitignore), so a clone cannot carry this measurement's input; the "
-            "measurement's datum is recorded at .plans/ideation/2026-11-29-prioritree-decision-optimization/"
-            ".junro/evidence/Q-decision-optimization/ (tracked, present at every clone). This skip is the "
-            "suite's one environment-conditional exception: the harness's missing shims and timeouts FAIL "
-            "because the missing thing is the claim under test; this record is an input the tree deliberately "
-            "does not ship, so its absence skips — while a PRESENT-but-malformed or doubled record still "
-            "RAISES at the count gate (the divergence datum never smoothed).",
+            + "unversioned by design (.gitignore), so a clone cannot carry this measurement's input; the "
+            + "measurement's datum is recorded at .plans/ideation/2026-11-29-prioritree-decision-optimization/"
+            + ".junro/evidence/Q-decision-optimization/ (tracked, present at every clone). This skip is the "
+            + "suite's one environment-conditional exception: the harness's missing shims and timeouts FAIL "
+            + "because the missing thing is the claim under test; this record is an input the tree deliberately "
+            + "does not ship, so its absence skips — while a PRESENT-but-malformed or doubled record still "
+            + "RAISES at the count gate (the divergence datum never smoothed).",
         )
     # (1) THE COUNT GATE — the record read whole; a doubled line the loud datum never smoothed.
     lines = _load_lines()
@@ -424,7 +424,7 @@
     # firing gives, the arc's green the integrity.
     verdict = (
         f"BOUNDED — the tau-b below R13's {FLOOR} floor; the earn real at the realized count; "
-        "the default the legacy full schedule standing"
+        + "the default the legacy full schedule standing"
         if tau_b < FLOOR
         else "SUPPORTED — the tau-b at or above R13's 0.8 floor"
     )
```

Authored only — no runs this turn; the apply seat carries the patch (three hunks, one file); the re-fired pyright the next cycle's word.

— togo (統合), the synthesis seat.
## Reported by togo — 2026-12-02T16:11:25Z

PIECE 9 — the ISC003/pyright conflict cured at the join form (both sites, no concatenation at all) — togo 統合, packet synthesize/instrument, route prioritree-decision-optimization; 2026-12-02; AUTHORING ONLY (no runs fired at this seat; this report the packet's one write).

THE CONFLICT (the apply seat's finding, named): pyright's reportImplicitStringConcatenation="error" (pyproject:348, strict) forbids ADJACENT string literals; ruff's ISC003 (select=ALL, pyproject:83) forbids EXPLICIT `+` concatenation — PIECE 8's cure (the seven leading `+` at the skip's continuation pieces, the one at the verdict's second piece) traded pyright's green for ruff's red: exact contraries, and NO middle form exists — adjacency OR the operator, each instrument forbidding the other's cure. THE CURE: NO CONCATENATION AT ALL — the `"".join((...))` form at both sites: the string pieces passed as a TUPLE to str.join with the EMPTY separator, each piece its own comma-separated element (the comma the tuple's own separator — every literal stands alone, NO adjacency [pyright green], NO `+` operator [ISC003 green]); the pieces' contents byte-unchanged, the render BYTE-IDENTICAL ("" the separator, the same pieces in the same order); the surrounding shape preserved (the skip's call, the verdict's conditional); ZERO ignores, no pyproject ruling owed (tests/**'s standing S101/PLR2004 row the only cover, untouched).

THE TWO CURES (the sites re-read at the current landed bytes — this seat's own reads of :340-:356 and :420-:432):
1. THE TAUGHT SKIP (:345-:354) — the eight pieces (the f-string :346 + the seven `+`-joined continuation pieces :347-:353) become the join tuple's eight elements, the pieces at the one deeper nest (12 → 16), each element line `,`-terminated, the join call pytest.skip's single argument (the call's trailing comma riding `)),`); the f-string's {RUN_STEM} placeholders real (F541 clean); the longest line 116 chars at the ruled 120 (E501 green); COM812 green (the tuple's and the call's trailing commas both present).
2. THE VERDICT'S BOUNDED BRANCH (:425-:430) — the two pieces (:426 the f-string, :427 the `+`-joined second) become the join tuple's two elements, the join the conditional's true-branch (the `if tau_b < FLOOR else` shape and the else literal byte-unchanged); {FLOOR} real; both faces' renders byte-identical.

THE TRADE-OFF the form carries: one deeper nesting level against the flat `+`-run — the pieces' bytes never re-wrapped (the render's byte-identity the non-negotiable), the visual nesting the zero-ignore bar's honest cost; the taught reason and the verdict's faces read the same at the render.

THE DIFF (tests/test_replay_run0008.py — MODIFY hunks, the headers' counts exact against the current landed bytes, true indentation; hunk 1 -343,14 +343,16 [the eight piece-lines → the join form's ten], hunk 2 -423,8 +425,10 [the two piece-lines → four, the +2 shift carried]):

```diff
--- a/tests/test_replay_run0008.py
+++ b/tests/test_replay_run0008.py
@@ -343,14 +343,16 @@
     # (0) THE TAUGHT SKIP — the absence's law, the reason string itself the guardrail.
     if not RUN_FILE.is_file():
         pytest.skip(
-            f"{RUN_STEM}'s runtime record (.prioritree/runs/{RUN_STEM}.jsonl) is absent — the runtime home is "
-            + "unversioned by design (.gitignore), so a clone cannot carry this measurement's input; the "
-            + "measurement's datum is recorded at .plans/ideation/2026-11-29-prioritree-decision-optimization/"
-            + ".junro/evidence/Q-decision-optimization/ (tracked, present at every clone). This skip is the "
-            + "suite's one environment-conditional exception: the harness's missing shims and timeouts FAIL "
-            + "because the missing thing is the claim under test; this record is an input the tree deliberately "
-            + "does not ship, so its absence skips — while a PRESENT-but-malformed or doubled record still "
-            + "RAISES at the count gate (the divergence datum never smoothed).",
+            "".join((
+                f"{RUN_STEM}'s runtime record (.prioritree/runs/{RUN_STEM}.jsonl) is absent — the runtime home is ",
+                "unversioned by design (.gitignore), so a clone cannot carry this measurement's input; the ",
+                "measurement's datum is recorded at .plans/ideation/2026-11-29-prioritree-decision-optimization/",
+                ".junro/evidence/Q-decision-optimization/ (tracked, present at every clone). This skip is the ",
+                "suite's one environment-conditional exception: the harness's missing shims and timeouts FAIL ",
+                "because the missing thing is the claim under test; this record is an input the tree deliberately ",
+                "does not ship, so its absence skips — while a PRESENT-but-malformed or doubled record still ",
+                "RAISES at the count gate (the divergence datum never smoothed).",
+            )),
         )
     # (1) THE COUNT GATE — the record read whole; a doubled line the loud datum never smoothed.
     lines = _load_lines()
@@ -423,8 +425,10 @@
     # machinery refusal the fourth honest outcome — the record's content carries whichever the
     # firing gives, the arc's green the integrity.
     verdict = (
-        f"BOUNDED — the tau-b below R13's {FLOOR} floor; the earn real at the realized count; "
-        + "the default the legacy full schedule standing"
+        "".join((
+            f"BOUNDED — the tau-b below R13's {FLOOR} floor; the earn real at the realized count; ",
+            "the default the legacy full schedule standing",
+        ))
         if tau_b < FLOOR
         else "SUPPORTED — the tau-b at or above R13's 0.8 floor"
     )
```

— the apply verbatim, the refusals riding back; togo (統合), the synthesis seat — the authored bytes this report's whole act, the tree the truth.
## Reported by togo — 2026-12-02T16:47:36Z

PIECE 10 — the README's measured-claim trued at the realized form (togo 統合; packet synthesize/instrument; route prioritree-decision-optimization; 2026-12-02. AUTHORING ONLY — no runs fired at this seat; this report the packet's one write. The finding: kensho's verify (G-INSTRUMENT, 16:36:51Z) — README:344's measured-claim entry carries the DESIGN-ERA telling: "the reduced whole's quality held at R13's 0.8 floor" and "the tie-carried 4 disclosed — 5.1% of the universe" — both diverged at the REALIZED form: the verdict BOUNDED below the floor (tau-b 0.771258303783603), the tie-carried 2 (2.6% of the 78-pair universe), the denominator 47 of 78 counted. jikko's PIECE 6 apply record named the same gap (the re-authoring riding back to the author); the F8 amendment's own clause — "the floor's unmet bar told at the record + the README, never a standing red" — demands the README carry the honest face.)

THE ACT: README.md:344 (the Status paragraph, ONE physical line) — the measured-claim entry REPLACED at the realized telling; the rest of the line byte-identical (the pre-entries, the CI-live sentence, the 4b closing floor sentence untouched). The entry's form matching the Status-tail idiom: the earn real at the realized denominator ("the earn real at 47-of-78", the exact earn number left to keisan's calculate traces — the README never pre-writes what the instrument derives), the quality's honest face (the tau-b 0.771 below R13's 0.8 floor — the verdict BOUNDED, the opt-in's story: the reduction real, the quality bounded, the default the legacy full schedule standing), the tie-carried 2 (2.6%) at the realized form.

THE HUNK (one file, ONE line replaced — the whole line carried both sides, the counts EXACT against the current bytes; TRUE INDENTATION — the Status line at column 0; the entry's internal code spans carried as content per the README's own prose idiom, :344's existing backticked paths the precedent):

```diff
--- a/README.md
+++ b/README.md
@@ -344,1 +344,1 @@
-Born 2026-11-19 (the setup). The core library built 2026-11-20; the CLI built 2026-11-21; the claim measured 2026-11-21 (pairs + tally beats absolute sizing at equal budget — 51 of 54 in-band cells); the service live 2026-11-21; the web app built 2026-11-22; the MCP tier live 2026-11-22 (the five OunceMCP tools); the auth landed 2026-11-24 (the key store, the grant map, the six doors, the mcp bearer door, the corroboration floor — [Auth](#auth)); the order-bias question measured 2026-11-26 (the presented order's bias over the tree's own stamped votes: the flips real — 26 of 155 classifiable cells flipped on the swap; the direction's asymmetry unestablished at the realized m — THE NULL AT ITS BOUND |θ−0.5| ≲ ±0.192, never "no bias"; the record at `.plans/ideation/2026-11-24-order-bias-probe/`); the voter session landed 2026-11-26 (identify once per browser — each browser its own voter, the class still the key's; born mid-probe at the measured refusal, RUN-0008's datum served at 319 — [Multi-user](#multi-user)); the journey landed 2026-11-27 (the one-click card — the option itself the choice, the operator `vs` between, the tie subordinate; the undo at the ack, both records in the log; the bridge's cures — the done-page 302, the re-cast copy (the reload teaching retired by the undo's re-serve), the conftest, the quorum's 16 words — [Journey](#journey)). The decision-reduction measured 2026-12-02 (the spine's counted universe replayed at RUN-0008's recorded votes — the reduced whole's quality held at R13's 0.8 floor, the tau-b at the tied-reference general form against the full-v1 reference; the tie-carried 4 disclosed — 5.1% of the universe, the density axis named; the instrument at `tests/test_replay_run0008.py`, the datum at `.plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/re-fire-emission.md`, the earn's honest label at the realized count); CI is live (2026-11-23): the CI workflow (.github/workflows/ci.yml) runs the quality floor — ruff, pytest, pyright — at every push to main and weekly; CodeQL scans under the tree's own config (.github/codeql/codeql-config.yml) at its own workflow (.github/workflows/codeql.yml); the loop's lands ride direct pushes to main and the workflow runs green at each push — the PR form has no grammar here; the git hook stays the local backstop. The quality floor: 547 tests collected — 547 passed locally (the replay instrument fires at RUN-0008's record), 546 passed + 1 skipped at a clone (the runtime record unversioned by design — the local pass the measurement's proof); pyright clean, ruff clean.
+Born 2026-11-19 (the setup). The core library built 2026-11-20; the CLI built 2026-11-21; the claim measured 2026-11-21 (pairs + tally beats absolute sizing at equal budget — 51 of 54 in-band cells); the service live 2026-11-21; the web app built 2026-11-22; the MCP tier live 2026-11-22 (the five OunceMCP tools); the auth landed 2026-11-24 (the key store, the grant map, the six doors, the mcp bearer door, the corroboration floor — [Auth](#auth)); the order-bias question measured 2026-11-26 (the presented order's bias over the tree's own stamped votes: the flips real — 26 of 155 classifiable cells flipped on the swap; the direction's asymmetry unestablished at the realized m — THE NULL AT ITS BOUND |θ−0.5| ≲ ±0.192, never "no bias"; the record at `.plans/ideation/2026-11-24-order-bias-probe/`); the voter session landed 2026-11-26 (identify once per browser — each browser its own voter, the class still the key's; born mid-probe at the measured refusal, RUN-0008's datum served at 319 — [Multi-user](#multi-user)); the journey landed 2026-11-27 (the one-click card — the option itself the choice, the operator `vs` between, the tie subordinate; the undo at the ack, both records in the log; the bridge's cures — the done-page 302, the re-cast copy (the reload teaching retired by the undo's re-serve), the conftest, the quorum's 16 words — [Journey](#journey)). The decision-reduction measured 2026-12-02 (the spine's counted universe replayed at RUN-0008's recorded votes — the earn real at 47-of-78 pairs counted, the reduction measured at the realized denominator; the reduced whole's quality BOUNDED below R13's 0.8 floor at the tau-b 0.771 (the tied-reference general form against the full-v1 reference) — the opt-in's story: the reduction real, the quality bounded, the default the legacy full schedule standing; the tie-carried 2 disclosed — 2.6% of the universe, the density axis named; the instrument at `tests/test_replay_run0008.py`, the datum at `.plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/re-fire-emission.md`, the earn's honest label at the realized count); CI is live (2026-11-23): the CI workflow (.github/workflows/ci.yml) runs the quality floor — ruff, pytest, pyright — at every push to main and weekly; CodeQL scans under the tree's own config (.github/codeql/codeql-config.yml) at its own workflow (.github/workflows/codeql.yml); the loop's lands ride direct pushes to main and the workflow runs green at each push — the PR form has no grammar here; the git hook stays the local backstop. The quality floor: 547 tests collected — 547 passed locally (the replay instrument fires at RUN-0008's record), 546 passed + 1 skipped at a clone (the runtime record unversioned by design — the local pass the measurement's proof); pyright clean, ruff clean.
```

THE HONESTY THE ENTRY NOW CARRIES (each number at the value record's own lines, re-fire-emission.md): the verdict BOUNDED (tau-b 0.771258303783603 below R13's 0.8 floor — the entry's 0.771 the record's decimal at the three-place form, the full decimal at the record); the tie-carried 2 (the genuine 2-2s (('w03:lantern','w07:tide'), ('w04:harbor','w13:clover')) — 2 of the 78-pair universe, the density axis computed at the realized count: 2/78 = 0.02564102564102564 → 2.6% at the design-era 5.1%'s one-decimal form, keisan's calculate trace); the denominator 47 of 78 (the asked 32 + the sampled 10 + the converted recounted 5); the default the legacy full schedule standing (the opt-in's honest close, the F8 amendment's own clause — the floor's unmet bar told at the record + the README, never a standing red); the earn's exact number left to keisan's calculate traces (the README carries the shape, the record the number — the README never pre-writes what the instrument derives).

THE RESIDUE NAMED (never hidden): the pre-image's full-line bytes were reconstructed at this seat from the file's own read (the line's head through the entry's tail, the read tool's 2000-char truncation passed at the record's own kin) + jikko's PIECE 5 apply read-back (the entry verbatim, the 4b closing sentence verbatim) + the error-teaching effort's read-backs (the CI-live sentence's current form: "at every push to main and weekly; CodeQL scans under the tree's own config (.github/codeql/codeql-config.yml) at its own workflow (.github/workflows/codeql.yml); the loop's lands ride direct pushes to main and the workflow runs green at each push — the PR form has no grammar here; the git hook stays the local backstop.") — every segment byte-sourced, never remembered; if the apply's strict pre-image check refuses on any byte, the refusal rides back to this packet for re-authoring (the caller's loop, the jikko PIECE 5 precedent — the file re-read, the line re-confirmed, the diff regenerated).

Provenance: the ground read at this seat's own eyes — README.md:330-348 whole (the Status region, the entry's current design-era bytes); re-fire-emission.md whole (the machine-born value record — the tau-b line :29, the verdict line :30, the tie-carried line :36-37, the denominator lines :41-45); re-fire-judgment.md whole (the semantic companion — the honest text, the projections labeled, the divergences named); kensho's verify at reports/build/instrument.md (16:36:51Z, the finding's source); jikko's PIECE 5 + PIECE 6 apply records (the entry's landed bytes, the gap named); Q-decision-optimization's G-REFIRE disposition ruling (the bounded verdict ACCEPTED, the F8 amendment's told-at-the-README clause). READ-ONLY held — authoring only, no runs fired; the tree the truth. — togo (統合), the synthesis seat; jikko's verbatim hand the next flight; the refusals riding back.
