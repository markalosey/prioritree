<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/decision-cost

**Route:** prioritree-decision-optimization (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T15:26:51Z |
| 2 | report | shindan | 2026-11-29T15:53:06Z |
## Reported by shindan — 2026-11-29T15:53:06Z

THE DECISION-COST DIAGNOSIS — shindan, packet research/decision-cost (the route prioritree-decision-optimization). One primary act: the honest condition of the current decision cost, at the run files' own lived bytes. Every count below is trace-carried (the calculate tool's trace lines, quoted by op and result) or tool-carried (the census and tally, the governed evidence surfaces); every split was verified at the record's line level (grep over the jsonl).

SURFACES READ: RUN-0008.jsonl whole (320 lines: 1 manifest + 319 votes), RUN-0009/0010/0011.jsonl whole, RUN-0001/0004 (manifests only, zero votes), census x4, tally RUN-0008, the store's route and this packet's dispatch, the service probe.

(1) RUN-0008 WHOLE — the order-bias datum, the largest lived run (319 votes; every other run file carries <=10 votes; RUN-0001 and RUN-0004 are manifest-only).

THE MANIFEST (line 1): 13 items w01:river...w13:clover; operator mark; question "Which word feels more pleasant to you?"; verdicts [prefer-a, prefer-b, tie]; quorum 1; registered 2026-11-26T03:42:13Z. Honest drift note: every record in every run file carries internal run_id "RUN-0001" — the filename is the run's identity; the field is drift (all 12 run files show it).

THE CENSUS (governed read): total 319 — the record's own claim confirmed. Per-item appearances: w01 55, w02-w08 49 each, w09-w13 48 each; sum 638 = 2x319 (sum op, trace-carried).

THE CLASS SPLIT (grep-verified, every line listed): llm 156 (moho 52, kensho 52, jikko 52 — each 26 canonical + 26 swapped); human 163 (mark 85 = the 78-pair canonical sweep + 7 swapped; "Mark Losey" 78 = the full swapped sweep). Identity note: the same human under two comparator_ids in one run.

THE PRESENTATION SPLIT: canonical 156, swapped 163.

THE PER-PAIR DISTRIBUTION (78 pairs; combination(13,2)=78 trace-carried): 71 pairs at exactly 4 votes (1 llm canonical + 1 llm swapped + 1 human canonical + 1 human swapped — the LLM pair-sets rotate: Set A pairs got moho-canonical + kensho-swapped, Set B jikko-canonical + moho-swapped, Set C kensho-canonical + jikko-swapped); 7 pairs at 5 (w01-02...w01-08: mark's aborted swapped batch VOTE-0235-0241, re-covered by the Mark Losey sweep); 0 pairs at the floor's minimum of 2. Arithmetic: 71x4 + 7x5 = 319. Cross-checks: my vote-level winner parse reproduces the tally's per-item wins EXACTLY (45, 41, 22, 26, 29, 20, 20, 41, 35, 3, 9, 2, 26; sum op = 319), losses sum 319, appearances sum 638; the tally ran clean — pairs_at_quorum 78/78, one connected component, no cycle, win-rate-v1, done:true.

THE SUPERSEDE LINKS: ZERO in RUN-0008 (grep across all runs: exactly 3 links live, all in the walks). The corrections' cost at this record: 0.

(2) THE COST'S SHAPE — the floor vs the lived.

The floor at this run's own shape: the manifest declares quorum 1; the floor's both-classes law (policy.py, the one home: ">=1 human AND >=1 llm per pair", enforced at the tally's coverage gate) sets the per-pair minimum at max(quorum, 2 classes) = 2. Theoretical minimum: 78 x 2 = 156 (multiply op, trace-carried).

Lived: 319. Ratio 2.0449x (divide op). Overhead: 163 votes (+104.5%).

THE HONEST ANATOMY — where the extra 163 went, the causes named at the record:
- CAUSE 1, the both-orders experiment's deliberate replication: +156 (78 llm swapped-presentation votes + 78 human swapped-presentation votes). Every pair was served twice per class, once per presentation order — that IS the order-bias datum's design (the serving surface's swap lane: "the both-orders experiment's second presentation"). Earned cost — the experiment's purpose — 95.7% of the overhead (divide 156/163, trace-carried).
- CAUSE 2, re-sends under identity drift: +7. mark's swapped session (16:21-16:23Z) covered 7 pairs (VOTE-0235-0241) and stopped; the re-do under "Mark Losey" (21:06Z onward) re-covered the same 7 pairs. 7 redundant human votes = the wasted-judgment count at the experiment's own design floor (multiply 78x4=312; subtract 319-312=7, both trace-carried); 4.3% of the overhead.
- CAUSE 3, corrections (supersede links): 0 — zero cost in this run.
- CAUSE 4, over-quorum votes beyond the design: none — the distribution is exactly the design's 4 per pair plus the 7 re-sends.
- The quorum's declaration is NOT a cause: the manifest says quorum 1. The dispatch's hypothesis "the 78x3 quorum?" is refused at the record — no pair was pushed by quorum; the doubling is the presentation replication, not the quorum. (The design floor 312 = 2.0x the tally floor 156, trace-carried by 312/156.)

(3) THE SMALLER RUNS — the journey walks (all 3 items -> 3 pairs, combination(3,2)=3 trace-carried; quorum 1; floor 3x2=6 trace-carried).

- RUN-0009 (river/meadow/willow, the blind-walk undo): 3 votes on ONE pair (meadow-river x3); willow never touched (census: 0 appearances). All 3 llm (moho x2, asi1 x1) — the pair is at quorum but UNCORROBORATED (missing human); 2 of 3 pairs never served. One supersede link (VOTE-0002 supersedes VOTE-0001 — "the eyes meant river, the click landed on meadow"). Lived cost: 3 judgments for 0 fully-covered pairs; the wrong click is 33.3% of the run's cost (divide 1/3, trace-carried). A tally here SAFE-HALTs (2 under-quorum pairs + 1 uncorroborated).
- RUN-0010 (oak/pine/birch): 7 votes, all 3 pairs covered AND corroborated (human moho + llm asi1 per pair; birch-oak carries 3 — the wrong click VOTE-0001 superseded by VOTE-0002). Floor 6, lived 7 — 2.33 votes per covered pair (divide 7/3), 1.167x the floor (divide 7/6): +1 correction = 14.3% of the run's cost (divide 1/7). Identity note: moho is HUMAN here (llm in 0008/0009 — the same id carries different classes across runs).
- RUN-0011 (told/lived/drift): identical shape — 7 votes, 3 pairs covered + corroborated, +1 correction (VOTE-0002 supersedes VOTE-0001 — "the eyes on lived (B), the click lands the left card (drift, A) — the mistake re-enacted, RUN-0010's convention"), 2.33 per pair, +16.7% over floor.
- Small-n whole: 17 judgments for 7 pair-coverages; the wrong-click correction class cost exactly 1 judgment per walk (3 total); the two completed walks each ran at 7/6 of the floor.

(4) THE CANONICAL ORDER AT THE PROBE'S BOUND — the order-bias bearing on the adaptive-serving question.

The measure: theta = P(the first-presented position wins) = the prefer-a share over the 319 lived verdicts (zero ties, grep-verified). Prefer-a 163, prefer-b 156.

- theta overall = 163/319 = 0.51097 (divide op, trace-carried); |theta - 0.5| = 7/638 = 0.01097 (divide op). The Wilson 95% bound: [0.4563, 0.5654] (wilson op, z=1.96) — it STRADDLES 0.5. The positional pull is NOT distinguishable from zero at this n; the largest bias not excluded is 0.0654 at the far edge (subtract op), 0.0437 at the near edge.
- By class: llm theta = 78/156 = 0.5000 EXACTLY (|dev| = 0 — the LLM verdicts split perfectly by position); human theta = 85/163 = 0.52147 (|dev| = 7/326 = 0.02147; Wilson [0.4452, 0.5968] — also straddling 0.5).
- The presentation split (the structure under the aggregate): canonical-presentation theta = 109/156 = 0.69872 (|dev| = 62/312 = 0.19872; Wilson [0.6227, 0.7652] — far from 0.5); swapped-presentation theta = 54/163 = 0.33129 (|dev| = 55/326 = 0.16871; Wilson [0.2636, 0.4067]). Read together: the lower-index item wins ~69% when shown first AND ~67% when shown second — the canonical ORDER (the manifest's listing) tracks the preference ranking (the tally's ranked whole: w02:meadow/w08:orchard at top, w12:thistle at bottom); the POSITION does not carry the tilt.
- The within-voter both-orders slice (the cleanest datum — no voter confound): mark's 7 both-orders pairs — canonical VOTE-0157-0159/0161-0163 (6 prefer-a, 1 prefer-b), swapped VOTE-0235-0241 (7 prefer-b — w01 won every swapped serve): 13 of 14 verdicts follow the ITEM; the single flip is w01-w05 (canonical said w05, swapped said w01). Item-stability, not position-following.
- The probe's own surface, honestly: the service's live probe (RUN-9999/next) answered HTTP 401 at this session — key-gated, the three-part grammar returned verbatim ("mint a key: prioritree key mint ..."). The datum lives in the file; the bound is computed at the record's own bytes.

THE BEARING, named honestly: at RUN-0008's lived data, the presented order's POSITIONAL pull is bounded at |theta - 0.5| = 0.011 with a 95% bound crossing zero — an adaptive scheduler's pair-selection does NOT inherit a demonstrated positional bias from the serving order at this datum. What the served order DOES carry is the canonical listing's quality correlation (0.699 first-item win rate in canonical form): a scheduler that treats the manifest order as a neutral frame mistakes a prior for a frame; one that exploits it holds an informative prior. Two caveats ride the bound: (a) n = 319 cannot exclude a position pull up to ~0.065 — a small bias can hide under this bound; (b) the human class never rotated voters across presentations (mark cast every canonical vote, "Mark Losey" every swapped vote), so the human slice's position-vs-voter confound stands unbroken at the record — only the LLM class rotated (each of moho/kensho/jikko cast one canonical set and one swapped set), and the LLM theta landed at exactly 0.500.

STANDING HONEST NOTES (the record's own condition, never hidden):
- The internal run_id field says "RUN-0001" in every record of every run file — the filename is the identity; the field is drift.
- Identity drift: "mark"/"Mark Losey" (one human, two ids, one run — the direct cause of the 7 re-sends); moho's class is llm in RUN-0008/0009 and human in RUN-0010/0011.
- RUN-0012 exists (recorded today 2026-11-29T15:41-42Z, moho's lived-cost walk — a sibling packet's run); not diagnosed here, out of this packet's scope.
- The free-tier law held: reads and this one report; no other cost.

THE WHOLE AT A GLANCE (every row):
- RUN-0008: floor 156, design floor 312, lived 319 = 2.045x floor; +156 the both-orders experiment (earned), +7 re-sends (waste), +0 corrections; 78/78 pairs corroborated; tally done.
- RUN-0009: floor 6, lived 3; 1 pair covered (uncorroborated, llm-only), 2 pairs never served; +1 correction (33.3% of the run); never talliable as-is.
- RUN-0010: floor 6, lived 7; 3 pairs covered + corroborated; +1 correction (14.3%).
- RUN-0011: floor 6, lived 7; 3 pairs covered + corroborated; +1 correction (14.3%).
- Total lived judgments across the four runs: 336 (sum op, trace-carried); corrections 3; re-sends 7; ties 0.
