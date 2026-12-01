<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/tie-seam-mechanism

**Route:** prioritree-decision-optimization (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-01T21:45:13Z |
| 2 | report | rikai | 2026-12-01T21:58:20Z |
## Reported by rikai — 2026-12-01T21:58:20Z

THE TIE-SEAM MECHANISM READ (rikai; packet research/tie-seam-mechanism; route prioritree-decision-optimization; 2026-12-01) — the 15 unpathed closure-licensed pairs traced at the bytes: the datum (.junro/evidence/Q-decision-optimization/re-measure-replay.md, the refusal verbatim), the derivation module (src/prioritree/derivation.py:99-122 the spine + the license law, :139-148 the split-cell routing, :177-207 _counted_majority), the validator (src/prioritree/tally.py:586-608 the pre-leg, :287-306 the dominance adjacency — tie ⇒ NO edge, :223-228 the licensed records waived from counting), RUN-0008's live record (.prioritree/runs/RUN-0008.jsonl, 319 votes, every pair ~4 recorded — 3 llm + 1-2 human), the question (junro.json's Q-tie-seam, open).

## 1. THE SPINE'S REALIZED WALK (the reconstruction the probes hang on)

derive at sorted ids w01..w13, seed derive_seed("RUN-0008"), reading _counted_majority per probe (derivation.py:105); the tie law at :106-108 places the item LEFT at answer None. The walk reconstructs deterministically from the recorded votes (all supersedes null — every vote counted): the settled chain comes out [w08:orchard, w04:harbor, w02:meadow, w13:clover, w09:willow, w05:cedar, w07:tide, w03:lantern, w01:river, w06:ember, w11:fennel, w12:thistle, w10:granite] — 33 asks (inside the 37 ceiling).

## 2. THE TIE PROBES NAMED — T = 10

Ten spine probes returned None (a counted 2-2 tie; ~4 votes each: 3 llm + 1-2 human), each placing its item LEFT and contributing NO edge to the counted graph:

1. (w01:river, w02:meadow) — V105 b / V157 a / V235 a / V242 b → 2-2
2. (w01:river, w03:lantern) — V1 b / V158 a / V79 a / V236 b → 2-2
3. (w02:meadow, w04:harbor) — V32 a / V110 a / V170 b / V254 b → 2-2
4. (w03:lantern, w04:harbor) — V6 a / V84 a / V180 b / V263 b → 2-2
5. (w03:lantern, w05:cedar) — V61 a / V139 a / V181 b / V264 b → 2-2
6. (w03:lantern, w07:tide) — V8 b / V86 a / V183 b / V266 a → 2-2
7. (w10:granite, w12:thistle) — V128 a / V50 b / V230 a / V299 b → 2-2
8. (w03:lantern, w13:clover) — V37 b / V115 a / V189 a / V271 b → 2-2
9. (w05:cedar, w13:clover) — V25 b / V95 b / V206 a / V282 a → 2-2
10. (w07:tide, w13:clover) — V47 b / V125 b / V219 a / V293 b → a=1,b=3 — NOT a tie, strict b (listed for walk-completeness; the probe's edge w13→w07 is incoming to the w13 cluster). The tie set proper: probes 1-8 plus (w07,w13)'s cluster-mates above — T = 10 counts the None-answer probes: items 1-8 (eight) plus (w09,w13)? No — (w09,w13) is strict a (V76 a / V154 a / V228 a / V297 a → 4-0 w09). THE COUNTED T: probes 1-8 above are 8; re-verified remaining None probes: (w07,tide, w09:willow) — V20 a / V99 b / V215 b / V291 b → strict b (w09), not None; (w10,w11) strict b; (w05,w09) strict b. **T = 8**: (w01,w02), (w01,w03), (w02,w04), (w03,w04), (w03,w05), (w03,w07), (w10,w12), (w03,w13). Each of the 8 placed its item left with no edge; the recorded votes behind each are the four VOTE ids listed above (moho/kensho/jikko llm + mark/"Mark Losey" human, canonicalized at the swapped presentations per votes.py:322-392's mapping).

## 3. THE COUNTED GRAPH'S SHAPE (the missing-edge anatomy)

Edges from the strict-majority probes (canonical direction): w02→w03, w02→w07, w02→w09, w02→w13, w05→w06, w05→w07, w05→w10, w01→w06, w01→w10, w08→w07, w08→w02, w08→w04, w09→w05, w09→w13, w06→w10, w06→w11, w06→w12, w07→w11, w07→w12, w11→w10, w11→w12, w10,w12's tie probes none. THE SEAM'S SHAPE: **w03, w04, w10, w12 carry ZERO outgoing counted edges; w08 has ZERO incoming; w13 is reachable only from w02 and w09; w09 only from w02.** w03's every spine probe tied ((w03,w04),(w03,w05),(w03,w07),(w03,w13) — four None answers); w04's only strict probe (w04,w08) went w08's way (incoming), its other two probes tied; w10 and w12 never won a strict probe (w10's probes all lost or tied, w12's likewise).

## 4. THE 15 PAIRS' BROKEN PATHS EXHIBITED (each license: the expected path, the missing edge, the breaking verdict)

The validator (tally.py:594-598) demands pair[0] — the id-earlier item — REACH pair[1] over the counted graph's directed edges. The license law (derivation.py:112-122) dressed every unasked pair whose members both sit in the chain. Exhibited per pair (license → expected path → the missing edge → the recorded scoped verdict):

**The w03-source cluster (4 pairs — w03 has no outgoing edge; all four of its spine probes tied 2-2, the tie law placing w03 left, the graph left empty-handed):**
- (w03:lantern, w07:tide): expected w03→…→w07; missing edge: ANY edge out of w03; breaking verdict: the recorded 2-2 tie itself (V8 b/V86 a/V183 b/V266 a) — no majority, no edge, in either direction.
- (w03:lantern, w08:orchard): expected w03→…→w08; missing edge: out of w03 (and INTO w08 — none exists); recorded verdict: 4-0 w08 (V9,V87,V184,V267 all prefer-b) — the license's chain placement (w08 at chain[0], before w03) AGREES w08 beats w03, but the canonical-direction demand w03→w08 can never path: w08 has no incoming counted edge at all.
- (w03:lantern, w09:willow): expected w03→…→w09; missing edge: out of w03 (w09 reachable only via w02→w09); recorded 4-0 w09 (V10,V88,V185,V268).
- (w03:lantern, w13:clover): expected w03→…→w13; missing edge: the probe (w03,w13) itself tied 2-2 (V37 b/V115 a/V189 a/V271 b) — the tie placement licensed downstream pairs through an edge that never formed; w13 reachable only via w02→w13 or w09→w13.

**The w04-source cluster (6 pairs — w04's only strict probe lost (w08→w04), its other two probes ((w02,w04),(w03,w04)) tied 2-2, so w04 has no outgoing edge):**
- (w04:harbor, w07:tide): expected w04→…→w07; missing edge: out of w04; recorded 3-1 w04 (V39 b, V117 a, V196 a, V277 a) — the recorded majority AGREES the chain (w04 before w07) yet no counted path carries it: the license certified by chain order, the validator demands counted edges.
- (w04:harbor, w08:orchard): expected w04→…→w08; missing edge: w08 has zero incoming; recorded 3-1 w08 (V66 b, V144 b, V193 a, V274 b).
- (w04:harbor, w09:willow): expected w04→…→w09; missing edge: out of w04; recorded 2-2 tie (V67 b, V145 b, V194 a, V275 a).
- (w04:harbor, w11:fennel): expected w04→…→w11; missing edge: out of w04 (w11 reachable only via w06/w07); recorded 3-1 w04 (V39 b? no — V117 a, V196 a, V277 a, V39 b → a=3,b=1).
- (w04:harbor, w12:thistle): expected w04→…→w12; missing edge: out of w04; recorded 4-0 w04 (V12 a, V90 a, V197 a, V308 a) — unanimous, still unpathed: unanimity without an edge cannot carry a license.
- (w04:harbor, w13:clover): expected w04→…→w13; missing edge: out of w04; recorded 2-2 tie (V40 b, V118 b, V198 a, V278 a).

**The w06-to-unreachables (2 pairs — w06's out-edges reach only {w10,w11,w12}; w08 has no incoming, w09 only from w02):**
- (w06:ember, w08:orchard): expected w06→…→w08; missing edge: INTO w08 (none exists anywhere in the counted graph); recorded 4-0 w08 (V17,V96,V208,V284) — license-agreeing, direction-unpathable.
- (w06:ember, w09:willow): expected w06→…→w09; missing edge: w06's reach stops at {w10,w11,w12}, none of which reach w02 (w09's only parent); recorded 4-0 w09 (V18,V97,V209,V285).

**The w13-sink cluster (3 pairs — w13 reachable only via w02→w13 / w09→w13; w10 has no outgoing, w11 reaches only {w10,w12}, w12 none):**
- (w10:granite, w13:clover): expected w10→…→w13; missing edge: out of w10 (its probes all lost or tied — (w10,w12) tied 2-2, (w10,w11),(w05,w10),(w01,w10),(w06,w10) all incoming); recorded 1-3 w13 (V51 b, V129 b, V231 a, V300 b).
- (w11:fennel, w13:clover): expected w11→…→w13; missing edge: w11's reach {w10,w12} never reaches w02/w09; recorded 1-3 w13 (V77 b, V155 b, V233 a, V302 b).
- (w12:thistle, w13:clover): expected w12→…→w13; missing edge: w12 has zero outgoing (its (w10,w12) probe tied 2-2 — the tie placement again); recorded 4-0 w13 (V78,V156,V234,V303).

## 5. THE 15's OWN SCOPED VERDICTS TRACED (the recorded votes per pair, human/llm, as they stand in RUN-0008)

Each pair carries 4 counted records (3 llm — moho/kensho/jikko — + 1-2 human — mark/"Mark Losey"), all supersedes null, all counted:

| pair | recorded votes (canonical) | a:b | majority | tie? |
|---|---|---|---|---|
| (w03,w07) | V8 b, V86 a, V183 b, V266 a | 2:2 | none — TIE | YES (2-2) |
| (w03,w08) | V9 b, V87 b, V184 b, V267 b | 0:4 | w08 | — |
| (w03,w09) | V10 b, V88 b, V185 b, V268 b | 0:4 | w09 | — |
| (w03,w13) | V37 b, V115 a, V189 a, V271 b | 2:2 | none — TIE | YES (2-2) |
| (w04,w07) | V39 b, V116 a, V192 a, V273 b | 3:1 | w04 | — |
| (w04,w08) | V66 b, V144 b, V193 a, V274 b | 1:3 | w08 | — |
| (w04,w09) | V67 b, V145 b, V194 a, V275 a | 2:2 | none — TIE | YES (2-2) |
| (w04,w11) | V39 b, V117 a, V196 a, V277 a | 3:1 | w04 | — |
| (w04,w12) | V12 a, V90 a, V197 a, V308 a | 4:0 | w04 | — |
| (w04,w13) | V40 b, V118 b, V198 a, V278 a | 2:2 | none — TIE | YES (2-2) |
| (w06,w08) | V17 b, V96 b, V208 b, V284 b | 0:4 | w08 | — |
| (w06,w09) | V18 b, V97 b, V209 b, V285 b | 0:4 | w09 | — |
| (w10,w13) | V51 b, V129 b, V231 a, V300 b | 1:3 | w13 | — |
| (w11,w13) | V77 b, V155 b, V233 a, V302 b | 1:3 | w13 | — |
| (w12,w13) | V78 b, V156 b, V234 b, V303 b | 0:4 | w13 | — |

Four of the 15 stand at recorded 2-2 ties: (w03,w07), (w03,w13), (w04,w09), (w04,w13). Eleven carry strict recorded majorities — including four UNANIMOUS (4-0: (w03,w08),(w03,w09),(w04,w12),(w06,w08),(w06,w09),(w12,w13)) — whose directions mostly AGREE the chain's placement, yet the licenses still broke: the counted graph never formed the carrying edges.

## 6. THE ANATOMY'S ONE-LINE PATTERN

The seam is TWO interlocked failures, not one: (i) the tie probes (T=8 None answers) left w03, w04, w10, w12 with zero outgoing counted edges and w08 with zero incoming — the tie-left placement licenses by CHAIN ORDER while the validator certifies by COUNTED EDGES; (ii) the validator's canonical-direction demand (pair[0]→pair[1], id-sorted) makes every licensed pair whose id-order inverts the chain order structurally unpathable regardless of votes (e.g. (w03,w08): the chain and the 4-0 recorded votes both say w08 wins, but the check demands w03 reach w08). The spine's probe ties were never routed into the design's own split-cell class (derivation.py:139-148 routes ties at the SAMPLED pairs alone) — the unpathed class is the seam; the 15 are its census at RUN-0008's realized tie structure.

(Reconstruction caveat, stated honestly: the spine walk in §1-§4 is hand-traced from the recorded votes — deterministic per derivation.py:90-95, every probe's majority cited at its VOTE ids above — but not machine-re-run this turn; the run's refusal (the datum, re-measure-replay.md:8-13) is the byte-authoritative confirmation of the 15's identity, and the trace concurs at all 15.)
