<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — validate/pilot

**Route:** prioritree-decision-optimization (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-30T20:05:01Z |
| 2 | report | kensho | 2026-11-30T20:07:20Z |
## Reported by kensho — 2026-11-30T20:07:20Z

KENSHO VERIFICATION REPORT — packet validate/pilot (G-PILOT's kensho leg), route prioritree-decision-optimization. Tree: /Users/marklosey/projects/prioritree. Fresh session, 2026-11-30. Bounds held: read-only + instrument runs only — no edits, no fixes.

VERDICT: GREEN AT EVERY CHECK — the pilot unit's landing verified AT THE TREE's bytes, never the reports; the three instruments re-run independently, all at the expected bytes verbatim.

(1) THE MODULE AT THE BYTES — src/prioritree/derivation.py (288 lines, read whole):
derive's signature (lines 73-78), quoted:
  def derive(
      ids: frozenset[str],
      seed: int,
      policy: AskPolicy,
      vote_log: Sequence[Mapping[str, object]],
  ) -> DerivedSchedule:
The spine: the binary-insertion over sorted(ids) (lines 99-111) — each item binary-search-inserted into the chain, the probes appended to ask_order, each probe's verdict read from the vote_log's weighted majority (_counted_majority, lines 177-207 — the superseded excluded, the citing counted, ties → None); the deterministic tie law (line 107): a tie or a new-item win places the new item LEFT of chain[mid]. The license classes (lines 115-122): schedule_pairs(ids) walked — pairs in asked → "counted", pairs whose both members sit in the chain → "closure-licensed". The s-draw (lines 123-129): the closure-licensed pairs id-sorted, random.Random(seed).shuffle (the seeded Fisher-Yates over the signature's own seed), the first policy.s drawn as the verify-sample, re-classified "verify-sampled". The contradiction loop (lines 130-159): each sampled pair's counted verdict vs its closure license — the UNANIMOUS OPPOSITE withdraws the POISONED CLUSTER (the closure-licensed skips whose chain path crosses the contradicted pair re-classified "counted", re-entering the ask-set in re_asks); a SPLIT CELL (a tie verdict on a pair carrying votes) excluded-and-reported in split_cells, never silent. The never-re-ask cap (lines 160-168): counted pairs NEVER re-asked — the collision check raises the three-part ValueError ("the re-asks disjoint from the counted set (counted pairs never re-asked)" | "... counted yet re-entering the ask-set" | "the cluster must draw from the closure-licensed skips alone — a derivation bug").
The invariant's signature (lines 210-226), quoted:
  def served_subset_declared(schedule: DerivedSchedule, ids: frozenset[str]) -> bool:
— every served pair (ask_order + re_asks) sits inside the declared universe (schedule_pairs over the ids); a pure predicate, fired at the tally gate's pre-leg. _refuse_policy (lines 229-288): the grammar's three-part refuser — TypeError for not-an-AskPolicy, s/seed not an int, manifest_order not a tuple; ValueError for the wrong kind, s < 1, a duplicate id — every refusal the "refused — expected: ... | found: ... | next: ..." form. AskPolicy (frozen: kind, s, seed, manifest_order) at lines 28-46; DerivedSchedule (ask_order, license_classes, sampled, re_asks, split_cells) at lines 49-70. derive touches nothing on disk — computed per call, never stored.

(2) THE SEAMS AT THE BYTES:
- run_store.py's _read_ask_policy_field (lines 328-379): the absent field → None (the legacy six-key line's honest default); the present field grammar-checked — not a dict → "the 'ask_policy' field a flat JSON object (kind, s, seed)"; the wrong kind → "kind exactly 'binary-insertion-spine'"; s below 1 → "s an int >= 1"; the seed via _require_int_field ("a JSON integer") — every refusal StoreRefusedError ThreePart-shaped naming the line and the repair path.
- The register's seventh-key write (lines 685-696): if ask_policy is not None — the seed's mint when absent, quoted: "if 'seed' not in ask_policy: ask_policy['seed'] = derive_seed(run_id)" (minted ONCE at the register act, the one place the door's run_id is known before the single write; the same dict object reaching the registry's manifest and the written line); then manifest_line["ask_policy"] = ask_policy.
- The load's carry: line 777 — ask_policy = _read_ask_policy_field(manifest_line, manifest_position, run_file) at the pre-pass; line 826 — session.register_run(manifest_items, operator, quorum_value, ask_policy) at the reconstruction.
- registry.py's RunManifest field (line 89): ask_policy: dict[str, int | str] | None = None — the seventh key; register_run's param (line 327): ask_policy: dict[str, int | str] | None = None, carried into the manifest at line 363.
- session.py's policy branch (lines 280-332): the manifest's ask_policy present → AskPolicy(kind, s, seed, manifest_order) constructed, derive called over (frozenset(manifest_order), the policy seed, the census's vote_log as the seven-field records); the walk (line 311): "for pair in derived.ask_order + derived.re_asks:" — the first pair under quorum or uncorroborated served, the census-aware pick preserved. The DONE's WITH string (lines 317-332), quoted:
  "all {counted} counted pairs (the spine's asked pairs WITH the verify-samples) at quorum k={manifest.quorum} AND corroborated (>=1 human AND >=1 llm per pair); the licensed skips waived at the floor's per-pair law, audited at the s-sample"
  (counted = sum(1 for kind in derived.license_classes.values() if kind != "closure-licensed")). The absent-policy path (lines 333-351): the legacy full-queue walk, byte-identical (the additive law).
- tally.py's re-scoped gate (lines 534-574): THE POLICY-KEYED UNIVERSE — ask_policy present → derive re-derived at the tally (the same pure call the session uses), the closure-licensed set EXCLUDED from expected_pairs (line 571-573), coverage_form = "spine-sampled-v1"; absent → the legacy full C(n,2) universe UNCHANGED, coverage_form = "full-v1". The validator's unpathed check (lines 580-602): every closure-licensed pair checked for a directed path in the counted graph (_dominance_adjacency + _reach); a dressed license → TallyRefusedError — expected "every closure-licensed pair pathed in the counted graph", found "dressed licenses (unpathed): ...", next_action "a validator failure is a derivation bug — never cured by voting". coverage_form's emission (line 661): coverage_form=coverage_form riding the TallyResult whole (the field at line 122: coverage_form: str).
- policy.py's told clause (lines 79-85), quoted:
  "The floor's told re-scope (the pilot's spine-sampled-v1 coverage): the predicate itself UNCHANGED -- the pure per-pair law stands; the coverage re-scopes the UNIVERSE the consumers iterate, never the predicate: the counted pairs (the spine's asked pairs WITH the verify-samples) carry the per-pair law whole, the closure-licensed skips WAIVED and told so, audited at the s-sample -- the 'WITH' form, never 'iff'."
- The knob at the three surfaces:
  cli.py — FLAG_ASK_POLICY = "--ask-policy" (line 63), FLAG_S = "--s" (64), FLAG_SEED = "--seed" (65); ASK_POLICY_SPINE = "spine" (73), ASK_POLICY_KIND = "binary-insertion-spine" (74); the register parser's three flags (lines 210-222); _command_register's branch (lines 308-315): the token "spine" alone legal (parser.error otherwise), ask_policy = {"kind": ASK_POLICY_KIND, "s": args.s}, the seed added when present; carried to Persist.register (lines 318-324).
  service.py — AskPolicyBody (lines 152-174): kind: Literal["binary-insertion-spine"] = "binary-insertion-spine", s: int = Field(ge=1, default=10), seed: int | None = None; RegisterRunRequest.ask_policy: AskPolicyBody | None = None (line 203); the route's write (lines 524-530): the dict built, the seed added when present, seam.register(..., ask_policy).
  mcp_server.py — AskPolicyBody (lines 148-163): the same three fields, descriptions carried; RegisterInput.ask_policy: AskPolicyBody | None = None (line 178); the register tool's wiring (lines 549-566): the docstring told — "ask_policy optional: the sitting's opt-in composed ask set -- the flat object {kind: \"binary-insertion-spine\", s: the verify-sample draw count (default 10), seed: the draw's seed (omitted, the door mints derive_seed(run_id) at register)}; omitted, the legacy full schedule (every pair asked)"; the same dict built and carried.

(3) THE ARCS AT THE BYTES:
- tests/test_derivation.py — 7 arcs: test_derive_is_deterministic (50), test_derive_is_set_keyed (71), test_spine_ask_count_n4 (101 — exactly 5), test_spine_ask_count_n13 (123), test_sample_draw_seed_reproducible (141), test_contradiction_withdraws_cluster (177), test_counted_never_reasked (221). The n=13 → 37 assertion (line 138), quoted:
  "assert len(schedule.ask_order) == 37"
  (the adversarial truth: every canonical pair's lex-later item prefer-b — the chain settles reverse-sorted, the sum ceil(log2(k)) over k = 2..13 exactly 37).
- tests/test_tally.py's three spine arcs: test_served_subset_declared_invariant (569 — the empty log's honest spine, every asked and re-asked pair inside schedule_pairs' universe, the classes covering the declared universe exactly); test_validator_catches_dressed_license (596 — exc_info.value.found == "dressed licenses (unpathed): (g, h)", the next_action "a validator failure is a derivation bug — never cured by voting"); test_gate_rescoped_universe (626 — the coverage_form assertions quoted: "assert spine.coverage_form == 'spine-sampled-v1'" (line 649) and "assert legacy.coverage_form == 'full-v1'" (line 662); the waived (a, d) ABSENT from the coverage's own maps; the legacy emission the pre-pilot known answer byte-identical, "full-v1" the lone new byte).
- tests/test_session.py's two: test_done_signal_rescoped_string (265 — the DONE's expected asserted against the WITH form verbatim: "all 5 counted pairs (the spine's asked pairs WITH the verify-samples) at quorum k=1 AND corroborated (>=1 human AND >=1 llm per pair); the licensed skips waived at the floor's per-pair law, audited at the s-sample"; the proof: 8 votes over the 4 spine-asked pairs, the 5th counted pair never asked, the waived skip never served); test_serve_walk_spine_order (293 — the served sequence IS the spine's probe order, ("a", "d") never served, zero votes on the waived skip).
- tests/test_run_store.py's two: test_manifest_seventh_key_grammar (334 — the three malformed policies each refusing ThreePart-shaped: "full-enumeration" → "binary-insertion-spine", s=0 → "int >= 1", seed "1" → "JSON integer", the manifest line named in found, the repair in next); test_backcompat_six_key_legacy (367 — "assert 'ask_policy' not in entries[0]" (line 380), the round trip byte-identical over the maps and every clock-free cast field, the full C(3,2) enumeration's next open pair served).

(4) THE FENCE + THE TOLD SITES:
- ci.yml:26 — "- name: test — pytest, the 536-suite" (run: make test); publish.yml:18 — the same bytes (both floors the same three steps: lint — ruff zero-findings, test — pytest the 536-suite, typecheck — pyright 0/0/0).
- README:63 — "The quality floor: 536 tests green, pyright clean, ruff clean."
- README:344 — the Status paragraph's closing sentence: "The quality floor: 536 tests green, pyright clean, ruff clean."
- README:174 — the WITH clause, its spine-sampled sentence quoted verbatim: "The spine-sampled form (the opt-in `--ask-policy spine` at register, coverage_form `spine-sampled-v1`) re-scopes the universe the gate iterates, never the law itself: the counted pairs (the spine's asks WITH the verify-samples) each carry the per-pair floor whole; the closure-licensed skips are waived at the per-pair law and audited at the s-sample (default 10) — the sampled contradictions re-asked as votes, the unpathed licenses halted at the tally's validator."
- README:73 — the register row's opt-in form: "| register | `prioritree register <id:label>... --operator-id <id> --question <text> [--quorum <n>] [--ask-policy spine [--s <n>] [--seed <n>]]` |"

(5) THE INDEPENDENT RE-RUNS (sequentially, one instrument per call, this session, 2026-11-30):
(a) The full suite (make test): the tail verbatim —
  "................................                                        [100%]
  536 passed in 43.11s"
  → "536 passed" verbatim. GREEN.
(b) ruff (make lint): verbatim —
  "uv run ruff check src/ tests/
  All checks passed!"
  → "All checks passed!" verbatim. GREEN.
(c) pyright (make typecheck): verbatim —
  "uv run pyright
  0 errors, 0 warnings, 0 informations"
  → "0 errors, 0 warnings, 0 informations" verbatim. GREEN.

THE VERDICT: each check green — the module, the seams, the arcs, the fence, the told sites, and the three instruments all at the expected bytes. Zero errors, zero warnings, zero findings. No finding named — the pilot unit's landing verified AT THE TREE; the runtime's word the verdict.

Bounds held: read-only + instrument runs only — no edits, no fixes landed this session.
