<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/mechanism-read

**Route:** prioritree-decision-optimization (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T15:26:51Z |
| 2 | report | rikai | 2026-11-29T15:43:18Z |
## Reported by rikai — 2026-11-29T15:43:18Z

THE MECHANISM READ — the decision machinery at the bytes (the seams an optimization would touch). All citations file:line under /Users/marklosey/projects/prioritree.

(1) THE SCHEDULER — src/prioritree/scheduler.py (whole, 106 lines)

The C(n,2) enumeration's exact form — scheduler.py:80-84: the ids are sorted lexicographically FIRST (Python codepoint order, no locale, no case-folding; scheduler.py:56-59: "the sort IS the stability mechanism, making enumeration a pure function of the SET"), then the i<j double loop in lexicographic order emits Pair(sorted[i], sorted[j]) — each pair id-sorted within by construction; the count law n(n-1)/2 (scheduler.py:60-61). Set-keyed stability: payload order irrelevant (scheduler.py:66-69).

The reserved seed seam, verbatim (scheduler.py:75-78, the schedule_pairs docstring): "The seed: the reserved seam parameter (op 2's own "seed?" optional form) — UNUSED by the ruled order (nothing stochastic remains at birth); carried so the hidden scheduler seam's widening (a future reproducible permutation: seed in, same permutation out) is additive, never rework." The module head names it too (scheduler.py:6-8: "the seed a reserved seam parameter dead at birth — the hidden scheduler seam's widening is additive, never rework (R6, the Parnas fence: no vote values, no comparators, not even counts)"). The seed parameter is accepted at scheduler.py:52 and NEVER read in the body — the function (:80-84) has no seed reference. derive_seed (scheduler.py:87-106): blake2b over the run_id's UTF-8 bytes, first 8 bytes big-endian (SEED_ALGORITHM="blake2b", SEED_BYTES=8, scheduler.py:23-24); the PYTHONHASHSEED trap named and foreclosed (scheduler.py:96-98).

What the serve path reads: CENSUS-AWARE in the pick, STATIC in the order. Session.next_pair (session.py:273-281): fresh manifest read; seed resolved (derive_seed(run_id) when None) and passed to schedule_pairs — dead inside; fresh census read per call; corroboration rollup over the run's COUNTED votes (_counted_class_counts, session.py:104-133); then the walk — the FIRST pair in the static queue whose census count < quorum (the census's AS-IS counts) OR whose counted rollup misses a class is served (session.py:278-281). The census-vs-weighted seam is named and carried, never reconciled (session.py:18-22): the quorum leg reads the census AS-IS (a superseded vote still counts toward quorum at the serve seam); the corroboration leg reads the weighted form (a superseded vote's class never corroborates).

(2) THE TALLY — src/prioritree/tally.py (572 lines)

Version stamp: TALLY_ALGORITHM = "win-rate-v1" (tally.py:52) — "an auditability contract with U5/U6 — which algorithm produced the emission; the method + a version index for the later probabilistic swap, an index NEVER a date — purity" (tally.py:49-51).

Counting pass (_count_votes, tally.py:188-242): weighted per-pair counts over the FULL expected universe, 0 included (tally.py:212); per-pair per-CLASS counts, every vocabulary class 0 included (tally.py:213-215); positional mapping (tally.py:224-234): PREFER_A ⇒ item_a win/item_b loss; PREFER_B ⇒ item_b win/item_a loss; else both +1 tie.

The coverage gate's four legs (tally.py:514-548), conditions at the bytes:
- leg 1 zero-coverage (tally.py:515-516): comparisons per item = wins+losses+ties; zero_coverage = the sorted ids with comparisons == 0.
- leg 2 connectivity (tally.py:517-518): counted_pairs = the expected pairs with pair_counts >= 1; components = _components(ids, counted_pairs) — union-find, ids-sorted within, smallest-id-ordered (tally.py:245-276); quorum shortfalls ride leg 3, the legs orthogonal (tally.py:250-251).
- leg 3 quorum (tally.py:519-521): shortfalls = [(pair, pair_counts[pair]) for pair in expected_pairs if pair_counts[pair] < manifest.quorum].
- leg 4 corroboration (tally.py:522-526): missing_class_pairs = [(pair, sorted(missing_classes(...))) for pair in expected_pairs if missing_classes(pair_class_counts[pair])].
- AND-composed (tally.py:527): "if zero_coverage or len(components) > 1 or shortfalls or missing_class_pairs" → TallyRefusedError, expected = "the coverage gate met: no zero-coverage item, the comparison graph connected, every pair at quorum k={manifest.quorum} AND corroborated (>=1 human AND >=1 llm per pair)" (tally.py:528-532); found reports ALL failing legs (tally.py:535-541; renderers at :346-380); next_action names the closing pairs and teaches the two gap kinds distinctly — bridging pairs for connectivity ("connectivity needs NEW comparisons", tally.py:403-410, the spanning-tree bridge rule), missing counts for quorum ("quorum needs MORE VOTES on existing pairs", :411-415), missing classes for corroboration ("corroboration needs votes from BOTH CLASSES on existing pairs", :416-422).

The cycle line (tally.py:301-343, with _dominance_adjacency :279-298): per pair the weighted verdict counts give ONE dominance direction (prefer-a majority ⇒ (item_a,item_b) edge; prefer-b ⇒ reverse; tie/equality ⇒ none, tally.py:291-295); DFS id-sorted over starts and neighbors, the first back-edge's path extracted as directed edges (tally.py:337-342); EMPTY when none. R11: cycles structural, never an error, never resolved by judgment (tally.py:7-9); a cycle NEVER blocks (tally.py:490-491); the ONE cycle named deterministically in the coverage data (CoverageDatum.cycle, tally.py:87, :553-554).

The Parnas fold (tally_votes, tally.py:466-572; the fold's statement :12-14): "The Parnas fold: the win-rate family the ONE algorithm behind this module seam, replaceable without touching any other unit — no score field crosses the vote interface." The score: _rank_groups (tally.py:425-463), key = (-Fraction(2·wins + ties, 2·comparisons), id) (tally.py:448-454) — exact rationals via stdlib Fraction, never floats (correctly-rounded floats can collapse mathematically-distinct rationals into a spurious shared group, tally.py:433-436); maximal equal-score runs, ids sorted within (tally.py:454-463). The chain's order: weight → count → gate → score → rank → emit, the gate BEFORE the score (division safety, tally.py:514, :439-441).

(3) THE FLOOR — policy.py:69-89

missing_classes is the corroboration law's ONE home. The law's exact bytes — policy.py:72-74: "F8's per-class quorum floor as a pure predicate -- the corroboration law (>=1 human AND >=1 llm) over one pair's per-class counted-vote rollup"; the mechanism at policy.py:89: "return COMPARATOR_CLASSES - {cls for cls, count in class_counts.items() if count >= 1}" — the vocabulary (votes.py:45: frozenset({"human", "llm"})) minus the classes with count >= 1; EMPTY when the pair corroborates. The weighted set is upstream by contract (policy.py:74-76: the run filter and exclusion set E already applied — a superseded vote's class never corroborates). Consumers: the tally's gate (tally.py:522-526) and the serving chain (session.py:277, :280 — amendment 22 extended the floor from the tally's gate to the serving seam; the predicate's ONE home cited at both).

(4) THE SERVE-SIDE SEAMS

runs.next's consumer path — the tiered delegation, the pair picked at ONE place:
- mcp_server.py:545-574: the runs.next tool — _seam.serve(body.run_id, body.seed) (mcp_server.py:561); ExhaustedQueue caught BY TYPE → the done:true outcome (:562-563); swap is presentation-tier only (:566-573).
- service_store.py:134-154: the locked serve — Lock(store_home) outermost, Persist.load(...).serve(seed) inside the acquire (service_store.py:153-154); the read locks too (a serve concurrent with a cast would catch the mid-append tail, :140-143).
- run_store.py:903-917: Persist.serve — verbatim delegation to the door's next_pair (run_store.py:917); ExhaustedQueue rides through BY TYPE (:909-911).
- session.py:236-296: Session.next_pair — THE pick (quoted in (1)). Every outer tier delegates; the CLI tier rides the same door (cli.py:296-319, the load+serve under one machine-wide lock).

votes.py's dedup map (votes.py:452, :656-670): the key is the eight fields — (run_id, canonical pair, mapped winner, comparator_id, comparator_class, notes, supersedes, presentation_order) — a pair's two orders two distinct judgments (the key carries presentation_order); a hit is the LOUD idempotent ack: the original handle, the original record, the UNCHANGED count, acknowledged=True (votes.py:666-670). The mint is per-store max+1 in the same synchronous act as the append (votes.py:672-689).

The supersede link's tally walk — tally.py:167-185 (_counted_records): the run filter, then the exclusion set E = {r.supersedes for r in the run's log if not None} — SET semantics, NO chain walk (tally.py:173-175: "every chain's interior is E, its uncited tip counted; the fork's two corrections citing one original: the original excluded ONCE, both corrections counted — one judgment, one unit of weight"). The same weighting form mirrored at the serving seam's corroboration consult (session.py:104-133). The cast door's supersede ground truth: same run, same pair, the caller's own hand (votes.py:620-655; the author mismatch SupersedeRefusedError at :647-655).

(5) THE OPTIMIZATION'S TOUCH MAP

The run file's schema (the constraint surface):
- The manifest line (run_store.py:617-628): kind, run_id, items ([[id,label],...]), operator {id, question, verdicts}, quorum, registered_at. THE PAIR-SET IS NOT DECLARED AT REGISTER — the manifest carries only item rows; every pair-set is DERIVED per call from the ids via schedule_pairs (tally.py:508; session.py:275; votes.py:590 the write gate; votes.py:720 the census).
- The vote lines (run_store.py:884-896): kind, vote_id, run_id, pair (as cited — the PRESENTED order), winner, comparator_id, comparator_class, recorded_at, notes, supersedes, presentation_order. Append-only; the load pre-pass refuses unknown kind tags (run_store.py:724-737) — the only legal kinds are 'manifest' (first line, once) and 'vote' (every later line).
- What the tally's coverage gate REQUIRES per pair: EVERY expected pair of the full C(n,2) universe at pair_counts >= quorum (leg 3) AND every class at count >= 1 (leg 4). Since quorum >= 1 is enforced at registration (registry.py:282-287 refuses < 1), a never-voted pair is ALWAYS a shortfall (0 < k) → SAFE HALT, the pair named in found (tally.py:372-374). ABSENCE OF VOTES IS THE ONLY FORM A "SKIPPED PAIR" CAN TAKE AT THE CURRENT SCHEMA — and the gate reads it as a shortfall, never as a skip.

(a) inference-skipping pairs:
- SEAMS THAT MOVE: the expected-universe derivation (tally.py:508) and the gate's legs 3/4 iteration (tally.py:519-526); the serve walk's universe (session.py:275); the census's universe (votes.py:720 — the 0-included init over schedule_pairs); the write gate's legal set (votes.py:589-590).
- SEAMS THAT STAND: the score and ranking (_rank_groups, tally.py:425-463 — reads only wins/losses/ties); the counting pass; the vote record schema; the dedup/mint; the corroboration predicate (policy.py:89 — operates on whatever rollup it is given).
- APPEND-ONLY CONSTRAINTS: the pair-set must become DATA — a manifest-line field (an additive widening of the manifest line; the load pre-pass would validate it) — or a new record kind would have to ride the file (a schema change to the loader's kind discipline, run_store.py:724-737: no skip-kind exists, the loader refuses unknown kinds). Without a declared pair-set the tally derives the FULL universe and demands every pair; the skip is unrepresentable — a skipped pair is a shortfall pair, a SAFE HALT.

(b) adaptive serving:
- SEAMS THAT MOVE: session.next_pair's walk (session.py:278-281 — currently the FIRST open pair in the static queue) OR, for a reproducible reordering, the reserved seed seam (scheduler.py:75-78) — the widening the composition itself names, ALREADY plumbed end-to-end: session.py:274-275 resolves the seed and passes it; mcp_server.py:554-556 documents it on the wire ("seed optional: the same seed re-serves the same pair deterministically; omitted, the default seed -- derived from run_id -- keeps the stable per-run order").
- SEAMS THAT STAND: the tally (the queue is NEVER read — the fence at tally.py:15-16: "no scheduling strategy (the expected pair SET cited as data)"); the vote write gate (a vote is legal on any registered pair — ingestion independent of scheduling, votes.py:548-549); the ledger; the gate. A permutation cannot change the emission: the tally reads the log, never the queue. The constraint is schedule_pairs's determinism law (scheduler.py:66-69) — any adaptive order must stay a pure function of (id-set, seed) or the re-run law breaks.

(c) early stopping:
- SEAMS THAT MOVE: the DONE signal (session.py:282-296; ExhaustedQueue at session.py:60-101 — expected: "all {len(queue)} scheduled pairs at quorum k={manifest.quorum} AND corroborated"); the tally's coverage gate (tally.py:527) — R12's strictly binary terminal states (tally.py:10-11) mean a coverage prefix ALWAYS refuses; the tally is well-defined at every prefix but the outcome is SAFE HALT (tally.py:495-497: "well-defined at EVERY coverage prefix (a refusal IS a defined outcome)").
- SEAMS THAT STAND: everything that scores — but the gate is the score's certification; an early stop wanting a ranked whole MUST move which pairs the gate demands, which reduces to (a)'s question: the expected universe. The tally never knows serving stopped — it re-derives from (manifest, vote_log) alone (tally.py:506-509).

(6) THE LOAD-BEARING QUESTION — the win-rate semantics vs a sort's total order

The emission is score-descending TIE GROUPS, not a chain (tally.py:97-99; the grouping at :454-463). Each item's score is a LOCAL average over the comparisons it was in (tally.py:448-452: Fraction(2·wins + ties, 2·comparisons), the denominator the item's OWN comparison count) — no cross-item precedence claim between groups is made or enforced: Copeland/win-rate does not read the group boundaries back (a lower-group item may have pairwise-beaten an upper-group item).

What the win-rate form KNOWS: per-item strength grounded only in comparisons actually made; the counts as first-class data (the three parallel per-item maps over every manifest id, tally.py:99-101, :559-561); a Condorcet cycle NEVER blocks (tally.py:490-491) — cycles dissolve into win fractions and are NAMED in the coverage data (:87, :553-554), never resolved by judgment (R11, :7-9); equal scores share a group (honest indifference — the deterministic id tie-break, :438-439, orders WITHIN a group: clerical, not a precedence claim).

What it LOSES: the total order's transitive chain — the ranked whole is a weak order; a single chain would demand breaking every cycle by fiat (the judgment R11 refuses) and would hide the counts behind positions.

What a sort KNOWS/LOSES: strict precedence between every two items — at the price of the cycle fact (broken by fiat) and the counts (derived from position, not data).

THE CONNECTIVITY LEG AS THE WIN-RATE FORM'S OWN CERTIFICATION: leg 2 (tally.py:517-518; _components, :245-276) demands exactly ONE component at DONE (tally.py:67-69: "at DONE exactly one: the connected whole, the connectivity fact's positive form"). Two items in different components have scores averaged over DISJOINT comparison sets — incommensurable exactly as averages over different populations; no chain of comparisons grounds their relative order. The connectivity leg certifies that every item's score sits on ONE common comparison scale — it is the win-rate form's own validity condition, not an external nicety. Leg 1 zero-coverage is the same fact's division-safety edge (tally.py:439-441: "division safety: every scored item has comparisons >= 1"; the score's denominator, :449-452).

FRAMED AT THE BYTES: does the optimization preserve the win-rate form's ground — that every cross-item claim is certified by a connected comparison graph — or trade it for a total order's convenience? Inference-skipping removes edges from exactly this graph; a skipped-pair scheme must keep the graph connected (the refusal's own spanning-tree bridge rule, tally.py:403-410, names the minimal closure: "connectivity needs NEW comparisons") or re-found the score on different semantics.
