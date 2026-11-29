<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesize/halt-completion

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T05:51:46Z |
| 2 | report | togo | 2026-11-29T05:55:19Z |
## Reported by togo — 2026-11-29T05:55:19Z

THE HALT-COMPLETION UNIT'S BUILD BRIEF — togo (統合), packet synthesize/halt-completion, route prioritree-error-teaching, 2026-11-29. The build's single governed artifact — the exact-task spec jikko's dispatch cites, byte-level where it matters. READ-ONLY held; the ground re-read this sitting (the design synthesis §2 — the halt ruled in-scope; hyoka's F3) + THE BYTES WHOLE (the premise law: mcp_server.py's halt region :100-502 — _HALT_CAP at :102, _shown :315-329, _found_sections :368-402, _next_action_sections :405-445, _capped_halt :448-502, the caller at :644-649; tests/test_mcp_server_face.py's halt arcs :405-470 + the caller fixture + the _cast helper's keyword form :168-174; the fence at 507 — the record unit landed). The brief-gate (G-HALT-COMPLETION-BRIEF) rules on it.

§0 THE PREMISE LAW'S DECISIVE CATCH — THE TRIGGER'S HOLE, DEEPER THAN THE DESIGN'S NAMED SITES. The design synthesis and F3 name the two RENDER legs (the uncapped joins at :397-401 and :439-444) — but reading _capped_halt's WHOLE body finds the gate itself: :496 `if len(shortfalls) <= _HALT_CAP:` — the VERBATIM pass-through branch fires on the SHORTFALLS leg ALONE. A PURE uncorroborated over-cap run (every pair AT quorum, >10 missing-class pairs — e.g. n=6, k=1, one llm vote per pair: 15 pairs at quorum, 15 missing human, ZERO shortfalls) rides the verbatim branch: the CORE's own render passes through UNCAPPED — the MCP's cap never fires, the O(n²) enumeration at the wire. THE CURE MUST WIDEN THE TRIGGER TOO — a render-leg cure alone would leave the pin's own construction uncapped (the pin FAILING at a brief that cured only the named sites). THE COMPLETE CURE: the trigger + the two render legs + the noun's generalization — four sites, one patch.

§1 THE CURE — the exact before/after pairs, each quoted from this sitting's reads.

(1) THE CONSTANT: `_HALT_CAP: Final[int] = 10` (:102) — MATCHED, never a new constant; the same cap serves both legs (the family's one bound).

(2) `_shown` GROWN (:315-329) — the noun parameter, the default keeping the existing bytes identical:
BEFORE (:327-329): `    if len(entries) <= _HALT_CAP:` / `        return ", ".join(entries)` / `    return f"{len(entries)} under-quorum pairs total; first {_HALT_CAP} shown: {', '.join(entries[:_HALT_CAP])}"`
AFTER: the signature `def _shown(entries: Sequence[str], *, noun: str = "under-quorum pairs") -> str:` (keyword-only per the family's fresh idiom); the over-cap line `    return f"{len(entries)} {noun} total; first {_HALT_CAP} shown: {', '.join(entries[:_HALT_CAP])}"` — THE DEFAULT'S RENDERED BYTES UNCHANGED (the existing arcs' assertions live); the docstring grown honestly (the noun names the leg; the under-quorum default; the uncorroborated calls at the corroboration legs — the provenance citing this brief).

(3) `_found_sections`'s UNCORROBORATED LEG (:397-401):
BEFORE: `    if missing_class_pairs:` / `        rendered = ", ".join(` / `            f"({pair.item_a}, {pair.item_b}) missing {', '.join(classes)}" for pair, classes in missing_class_pairs` / `        )` / `        sections.append(f"uncorroborated pairs: {rendered}")`
AFTER: `    if missing_class_pairs:` / `        shown = _shown(` / `            [f"({pair.item_a}, {pair.item_b}) missing {', '.join(classes)}" for pair, classes in missing_class_pairs],` / `            noun="uncorroborated pairs",` / `        )` / `        sections.append(f"uncorroborated pairs: {shown}")`

(4) `_next_action_sections`'s CORROBORATING LEG (:439-444):
BEFORE: `    if missing_class_pairs:` / `        rendered = ", ".join(` / `            f"({pair.item_a}, {pair.item_b}) needs {', '.join(classes)}" for pair, classes in missing_class_pairs` / `        )` / `        floor_head = f"cast the corroborating votes: {rendered}"` / `        sections.append(f"{floor_head} -- corroboration needs votes from BOTH CLASSES on existing pairs")`
AFTER: `    if missing_class_pairs:` / `        shown = _shown(` / `            [f"({pair.item_a}, {pair.item_b}) needs {', '.join(classes)}" for pair, classes in missing_class_pairs],` / `            noun="uncorroborated pairs",` / `        )` / `        sections.append(f"cast the corroborating votes: {shown} -- corroboration needs votes from BOTH CLASSES on existing pairs")` (the floor_head intermediate retired at the re-shape)

(5) THE TRIGGER WIDENED (:496):
BEFORE: `    if len(shortfalls) <= _HALT_CAP:`
AFTER: `    if len(shortfalls) <= _HALT_CAP and len(missing_class_pairs) <= _HALT_CAP:`
The verbatim branch fires ONLY when BOTH enumerations fit the cap; either leg over-cap → the re-derived render (where both legs now cap).

(6) THE DOCSTRINGS amended per the honest-cure law: _capped_halt's :451-452 "the under-quorum enumeration (leg 3 in found AND next_action, both O(n^2)) rendered CAPPED" → "the under-quorum AND uncorroborated enumerations (found AND next_action) rendered CAPPED"; :461-463 "At ten or fewer shortfalls the refusal's own fields pass through VERBATIM (the cap never fires)" → "At ten or fewer shortfalls AND ten or fewer uncorroborated pairs the refusal's own fields pass through VERBATIM (the caps never fire)"; _found_sections' summary ":375 leg 3 at the cap" → "legs 3-4 at the cap"; _next_action_sections' :417 "the shortfall enumeration capped at ten (F8)" → "both enumerations capped at ten (F8)". The render-form note: the section head + the capped form renders "uncorroborated pairs: 15 uncorroborated pairs total; first 10 shown: …" — the SAME head+count form as the under-quorum precedent's byte-matched shape (the family's own form, the existing arcs' :469 convention).

§2 THE PIN — ONE arc, its home tests/test_mcp_server_face.py (the halt arcs' own lane; the file's docstring section (3) grown per the honest-cure law — the third probe named). THE CONSTRUCTION (the pure case — the trigger's own hole): n=6, quorum 1, ONE llm vote per canonical pair (15 casts) → every pair AT quorum, all 15 missing human — the halt fires at the uncorroborated leg ALONE. THE BODY (the file's own idiom — the payload form, pytest.raises(InvalidInput) per :437-440; the canonical pairs derived, never hand-listed — the shaper's own derivation):

    def test_halt_uncorroborated_leg_capped(caller: str) -> None:
        """The pure uncorroborated over-cap => the trigger widened, both legs capped, the elision named twice.

        Fifteen at-quorum pairs all missing human (n=6, k=1, one llm vote per
        canonical pair): zero shortfalls -- the widened trigger's own case --
        the re-derived render caps the uncorroborated enumeration in found AND
        next_action (count == 2), the first ten shown ((c, d) the tenth), the
        eleventh ((c, e)) capped out; the other legs absent (the pure case).
        """
        _register(caller, ["a", "b", "c", "d", "e", "f"])
        for pair in schedule_pairs(["a", "b", "c", "d", "e", "f"]):
            _cast(caller, [pair.item_a, pair.item_b], "prefer-a", "x", comparator_class="llm")
        with pytest.raises(InvalidInput) as raised:
            mcp_server.tally(TallyInput(run_id=_RUN_ID))
        payload = str(raised.value)
        assert payload.count("15 uncorroborated pairs total; first 10 shown") == 2
        assert "(c, d) missing human" in payload
        assert "(c, e) missing human" not in payload
        assert "zero-coverage items" not in payload
        assert "under-quorum pairs" not in payload
        assert "cast the corroborating votes" in payload

THE IMPORT grown at the file's first-party block (sorted): `from prioritree.scheduler import schedule_pairs` — the canonical derivation the shaper itself uses (:479), never a hand-listed pair set. THE _CAST CALL per the helper's own keyword form (:168-174: comparator_id, comparator_class the named args; the token granted with the class). THE NAME per the naming law: the act "the halt's uncorroborated leg capped" — test_halt_uncorroborated_leg_capped (the subject_verb_evidence form, the file's test_halt_* family). THE ARC IS THE DEATH PIN: before the cure this construction rides the verbatim branch (the core's 15-pair enumeration, the assertions failing at the count form's absence); after, the capped form — the unbounded enumeration's death certificate. THE EXISTING ARCS UNAFFECTED (verified at their bytes: :444's count is on the under-quorum string — the uncorroborated string differs; :445-446's "0 of 1" needles never in the uncorroborated entries; the wire arc's :469 head-form unchanged) — the mixed case (15 shortfalls AND 15 uncorroborated, zero votes) now carries BOTH capped forms in its payload, its assertions still green.

§3 THE FENCE — the four count surfaces at 507 (read this sitting, the record unit landed): ci.yml:26 + publish.yml:18 — BEFORE "the 507-suite" → AFTER "the **508**-suite"; README.md:61 + :342 — BEFORE "507 tests green" → AFTER "**508** tests green" (one glyph each; the lines' other numbers untouched). THE TEST FILE'S HEADER: the docstring's section (3) grown — BEFORE (:27-32, the load-bearing clause): "and the K=10 capped render probed twice -- the raised payload (legs 1-2 whole, the elision named in found AND next_action, the first ten shown, the eleventh capped) and the wire (the same render clipped at Limits.max_error_chars=300..." → AFTER: "and the K=10 capped render probed THRICE -- the raised payload (legs 1-2 whole, the elision named in found AND next_action, the first ten shown, the eleventh capped), the wire (the same render clipped at Limits.max_error_chars=300...", plus the new clause: ", and the pure uncorroborated over-cap (the widened trigger's own case: zero shortfalls, fifteen missing-class pairs -- both legs capped, the uncorroborated elision named twice)". THE FLOOR: 507 + 1 = 508.

§4 THE BOUNDS. TREE-ONLY (the sdist carries no tests; the module's changes ride the wheel — the release cargo named at the design). THE VERSION UNTOUCHED (pyproject:3 stands 0.1.0; 0.2.0 at the close). ONE PATCH ONE PURPOSE ONE DISPATCH: FIVE FILES — src/prioritree/mcp_server.py + tests/test_mcp_server_face.py + .github/workflows/ci.yml + .github/workflows/publish.yml + README.md; ZERO OVERLAP with the landed units' sets (the idiom: the 7 class modules + test_refusal_idiom.py; the cure: cli.py + test_cli.py; the record: refusal_record.py + the 7 class modules + conftest.py + test_refusal_record.py — mcp_server.py and test_mcp_server_face.py untouched by all three); the parts INSEPARABLE (the trigger without the render-leg cure re-derives and renders uncapped; the render-leg cure without the trigger never fires at the pure case — the pin the proof of both). THE RETURN FORMS: the patch's files list; the floor at "508 passed" verbatim; the fence's read-backs (the four count surfaces + the header's grown (3) clause); ruff "All checks passed!" + pyright "0 errors, 0 warnings, 0 informations" verbatim; the pin green within the 508 + the existing capped arcs still green (the mixed case's payload carrying both capped forms); any finding FIXED IN THE SAME TURN. THE GATE: G-HALT-COMPLETION (deterministic-check) — the 508 floor + ruff zero + pyright 0/0/0 + KENSHO'S INDEPENDENT RE-RUN (the build-add auto-stamp minting this packet + the brief-gate; the precedence law held).

READ-BACK CONFIRMED: every BEFORE line quoted from this sitting's reads — _shown :315-329 (the hardcoded noun at :329), the two uncapped legs :397-401 + :439-444 (the plain joins, floor_head at :443), the trigger :496 (the shortfalls-only gate — §0's catch), the docstrings :451-452/:461-463/:375/:417, the caller :644-649; the test file's halt arcs :405-470 (the construction idiom, the assertion forms, the count==2 convention), the _cast helper's keyword form :168-174, the caller fixture :177-201; the fence at 507 (ci.yml:26 + README:61 read; publish.yml:18 + README:342 standing at the record unit's landed count — the design's arithmetic 491+10+1+5=507 confirmed at the bytes); the design synthesis §2 + hyoka's F3 re-read at the prior sittings, their named sites re-verified identical this sitting. The brief-gate's ruling is the collaborator's, never this seat's.

PROVENANCE: reports/synthesize/error-design.md §2; reports/design/adversarial.md §1c (F3); the tree's bytes read this sitting (mcp_server.py's halt region + the constant + the caller; test_mcp_server_face.py's header + fixture + helper + halt arcs; the fence surfaces). No file touched; this packet report the store's only write. The brief compact returned to the dispatching surface.
