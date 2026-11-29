<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesize/refusal-idiom

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T01:23:53Z |
| 2 | report | togo | 2026-11-29T01:25:44Z |
## Reported by togo — 2026-11-29T01:25:44Z

THE REFUSAL-IDIOM UNIT'S BUILD BRIEF — togo (統合), packet synthesize/refusal-idiom, route prioritree-error-teaching, 2026-11-29. One primary act: the build's single governed artifact — the exact-task spec jikko's dispatch cites, byte-level where it matters. READ-ONLY held; the ground re-read this sitting (the design synthesis §1/§3 — the sentinel's form, the fence, the floor arithmetic; the census §1-§3) + EVERY SITE RE-READ AT THE CURRENT BYTES (the premise law — the nine constructors, the fence's kin, the four citing surfaces, the test-header convention). This seat decides nothing; the brief-gate (G-REFUSAL-IDIOM-BRIEF) rules on it.

§0 THE PREMISE, RESTATED NEVER RE-DERIVED (the discovery's proof, standing): all 81 construction call sites ALREADY pass keywords (the census §3 — every site read; the discipline held by convention); ZERO call-site churn is this unit's whole price proposition — the sentinel ENFORCES what convention holds. The floor today: 491 passed (the maintenance pin standing); the citing surfaces at 491 (re-read this sitting).

§1 THE SENTINEL — the exact signature line, all nine sites, verified at the current bytes this sitting:

    def __init__(self, *, expected: str, found: str, next_action: str) -> None:

THE NINE SITES (each re-read at its current bytes, the BEFORE form verbatim `def __init__(self, expected: str, found: str, next_action: str) -> None:`):
1. registry.py:103 (RegistryRefusedError, class :89)
2. votes.py:160 (VotesRefusedError, class :144)
3. votes.py:191 (SupersedeRefusedError, class :175)
4. tally.py:138 (TallyRefusedError, class :122)
5. run_store.py:94 (StoreRefusedError, class :77)
6. key_store.py:81 (KeyStoreRefusedError, class :65)
7. key_verify.py:60 (KeyVerifyError, class :41)
8. key_verify.py:98 (KeyScopeError, class :78)
9. web.py:224 (CsrfRefusedError, class :207)

THE RULED MINIMALISM: ONLY the signature line changes at each site — the `*` sentinel inserted after `self,`; NOTHING ELSE in the seven class modules moves (the field assignments, the message mint at each super().__init__ — registry.py:115, votes.py:172/:205, tally.py:150, run_store.py:108, key_store.py:95, key_verify.py:75/:113, web.py:229 — the _prefix constants, the docstrings ALL STAND: they describe the fields, never the binding form; the sentinel changes no behavior, no message, no contract — it makes the positional lie a TypeError at binding). ZERO call-site edits (§0's premise).

§2 THE MACHINE CHECK — the source-scan arc, its mechanics named exactly; THE VOCABULARY FENCE RULED (each boundary with its reason).

THE FENCE, DRAWN BEFORE THE ASSERTION GUARDS (an assertion over an undrawn fence asserts nothing):
IN — the NINE family classes' vocabulary (the names the scan registers): RegistryRefusedError, VotesRefusedError, SupersedeRefusedError, TallyRefusedError, StoreRefusedError, KeyStoreRefusedError, KeyVerifyError, KeyScopeError, CsrfRefusedError.
OUT, each with its reason (named in the arc's docstring as the excluded kin, never silent):
- ExhaustedQueue (session.py:60) — the DONE signal, a terminal state never a refusal; the suffix-free name per the N818 law ("the Error suffix in this family marks the refusal lineage" — the class's own docstring :70-71); "exhausted —" never "refused —"; exit 0, never in the refusal vocabulary.
- THE TWO IMPORT-TIME RUNTIMEERRORS (web.py:146-156 — the under-floor secret guard; web.py:376-382 — the SessionMiddleware assert-guard; F1's named pair, re-read this sitting): stdlib RuntimeError carriers, import-time, pre-surface pre-runtime — they carry the three-part TEXT (the tree's teaching discipline at a stdlib carrier) but are NEVER family constructors; the check's grammar (the class-name construction regex) cannot see them, and the record's runtime set excludes them by construction (no runtime mint, no refusal path). The fence's docstring names them EXCLUDED KIN.
- THE PYDANTIC VALIDATOR'S ValueError (mcp_server.py:159-165, _unique_nonempty raising ValueError(_ITEMS_RULE) at :164 — re-read this sitting) — the SUBSTRATE's own grammar and channel (pydantic's schema-validation lineage), never the family's.
- THE INTERNAL GUARD RAISES (acceptance.py:197/:250 + budget_curve.py:177 — hyoka's sweep) — the probes' own invariants, outside the twelve-tier refusal ground, never stranger-facing.

THE SCAN'S MECHANICS, EXACT:
- THE SCOPE: src/prioritree/ ONLY — `Path(__file__).resolve().parents[1] / "src" / "prioritree"` + `.rglob("*.py")` (the tree's own location truth; __pycache__ carries no .py); NEVER tests/ (the pin's own positional constructions are the rejection proofs — the scan would false-fire on its own guard; the design's ruled scope, restated).
- THE REGEX: the nine names joined, `rf"\b({'|'.join(cls.__name__ for cls in _FAMILY)})\s*\("` — the class-name-followed-by-parenthesis form; the CLASS DEFINITIONS match too (the vocabulary closure at the class level: a tenth REFUSAL class defined but never constructed STILL FAILS — the closure whole).
- THE ASSERTION: SET EQUALITY — the found set == the expected nine; a tenth class fails LOUDLY WITH ITS NAME: the failure message carries the symmetric difference (`unexpected={sorted(found - expected)}`, `missing={sorted(expected - found)}`) — the audit guarantee "grep for refuse( and you have audited the entire failure vocabulary" made MECHANICAL: the vocabulary's completeness FORCED at every floor run.
- THE COUNT NOT RULED: the scan asserts the VOCABULARY (the names' closure), never the 81-site count (the count changes with every edit; the census the one-time record, the scan the standing closure).

THE ARC'S BODY (the design's shape, the file's own idiom):

    def test_refusal_vocabulary_complete() -> None:
        """The source scan asserts the refusal vocabulary closed at the nine — any tenth class fails with its name.

        The fence: IN the nine family classes; OUT the excluded kin, each with its reason —
        ExhaustedQueue (the DONE signal, never a refusal, the N818 law), the two import-time
        RuntimeErrors (web.py's secret + SessionMiddleware guards: stdlib carriers, pre-surface,
        the three-part text never a family constructor), the pydantic ValueError (the substrate's
        grammar), the internal guard raises (never stranger-facing). The scope src/prioritree only,
        never tests/ — the pin's own positional constructions are the rejection proofs.
        """
        (the walk + the regex + the set-equality assertion per §2's mechanics)

§3 THE PARAMETRIZED SENTINEL PIN — nine rows, the arc's exact body:

    @pytest.mark.parametrize("cls", [RegistryRefusedError, VotesRefusedError, SupersedeRefusedError, TallyRefusedError, StoreRefusedError, KeyStoreRefusedError, KeyVerifyError, KeyScopeError, CsrfRefusedError])
    def test_refusal_constructors_reject_positional(cls: type[Exception]) -> None:
        """Each family constructor rejects positional construction — the sentinel's binding TypeError the guard."""
        with pytest.raises(TypeError) as info:
            cls("expected", "found", "next_action")
        assert "positional argument" in str(info.value)

THE MESSAGE FORM RULED (the dispatch's own question): the pin asserts the SUBSTRING "positional argument" — LOOSE ENOUGH to survive Python's message drift across versions (the exact wording "takes N positional arguments but M were given" has drifted before), EXACT ENOUGH to prove the rejection is the BINDING class (the constructor bodies cannot raise TypeError — the field assignments and the f-string mint are TypeError-free by construction; any TypeError at a positional call IS the sentinel's binding refusal; the substring names it). NEVER the full message (drift-breaking); never bare pytest.raises(TypeError) without the substring (a future TypeError from elsewhere in the body would pass silently — the substring closes that hole).

THE IMPORTS (the new test module's block): pathlib.Path; typing.Final; pytest; the nine classes from their seven homes (prioritree.registry.RegistryRefusedError; prioritree.votes.{VotesRefusedError, SupersedeRefusedError}; prioritree.tally.TallyRefusedError; prioritree.run_store.StoreRefusedError; prioritree.key_store.KeyStoreRefusedError; prioritree.key_verify.{KeyVerifyError, KeyScopeError}; prioritree.web.CsrfRefusedError) — web.py's import rides the conftest's service-first pre-import (FR-MEM-0045's teaching, standing — named, never re-cured here).

§4 THE NEW TEST FILE — the naming law + the header. THE NAME: the act-statement's first word — the refusal-idiom unit's arcs → `tests/test_refusal_idiom.py`. THE HEADER (the tree's own test-module convention — the arcs enumerated, the five fields named at the module level, the provenance cited):

    # Copyright (C) 2026 Mark Losey. All rights reserved.
    """The refusal-idiom unit's tests — the two arcs (refusal-idiom-brief §2-§3).

    Purpose: guard the refusal grammar's construction vocabulary — the audit guarantee
    "grep for refuse( and you have audited the entire failure vocabulary" made
    mechanical (the source scan, the fence drawn) and the keyword-only sentinel
    pinned per class (the parametrized positional rejection).
    Refuses when: never — the arcs assert, never gate.
    Re-run: deterministic — the scan reads the tree's own source bytes; the pin
    constructs at the binding, never the store (no file written, no door touched).
    Touches: nothing — the scan READS src/prioritree only (never tests/); the pin
    constructs refusal classes in-process.
    Provenance: refusal-idiom-brief §2-§3, packet synthesize/refusal-idiom, route
    prioritree-error-teaching, 2026-11-29 session; the design synthesis §1/§3
    (reports/synthesize/error-design.md); the census (reports/research/refusal-census.md).
    """

§5 THE FENCE — the four citing surfaces' exact before/after pairs, read at the current bytes this sitting:
1. .github/workflows/ci.yml:26 — BEFORE: `      - name: test — pytest, the 491-suite` → AFTER: `      - name: test — pytest, the 501-suite`
2. .github/workflows/publish.yml:18 — BEFORE: `      - name: test — pytest, the 491-suite` → AFTER: `      - name: test — pytest, the 501-suite`
3. README.md:61 — BEFORE (the line's floor clause): `The quality floor: 491 tests green, pyright clean, ruff clean.` → AFTER: `The quality floor: 501 tests green, pyright clean, ruff clean.` (the line's other content untouched — the seven deps' enumeration stands)
4. README.md:342 — BEFORE (the Status line's tail): `The quality floor: 491 tests green, pyright clean, ruff clean.` → AFTER: the same clause at `501 tests green` — ONE GLYPH (491 → 501); the line's other numbers (the dates, the cell counts) untouched.
THE FLOOR'S ARITHMETIC: 491 + 1 (the machine check) + 9 (the pin's parametrized rows) = 501 — the design's bound reached at the minimal churn; the honest-cure law held (the fence rides the same patch, the drift class refused).

§6 THE UNIT'S BOUNDS. TREE-ONLY BYTES (the sdist's curated set carries no tests — the pin ships nothing). THE VERSION FIELD UNTOUCHED (pyproject:3 stands 0.1.0; 0.2.0 fires at the close per the release ruling — never this unit's act). ONE PATCH ONE PURPOSE ONE DISPATCH (the transport law): the sentinel (9 lines across 7 src files) + the machine check + the pin (1 new test file) + the fence (4 citing surfaces) — 12 files, one patch: src/prioritree/{registry,votes,tally,run_store,key_store,key_verify,web}.py + tests/test_refusal_idiom.py (NEW) + .github/workflows/{ci,publish}.yml + README.md. THE RETURN FORMS (the build's report): the patch's files list; the floor at "501 passed" verbatim; the fence's four read-backs (each surface's new line quoted); ruff "All checks passed!" + pyright "0 errors, 0 warnings, 0 informations" verbatim; the machine check's own run green (the vocabulary closed at nine); any finding FIXED IN THE SAME TURN, never a batch pile. THE GATE: G-REFUSAL-IDIOM (deterministic-check) — the 501 floor + ruff zero + pyright 0/0/0 + KENSHO'S INDEPENDENT RE-RUN (the build-add auto-stamp minting this packet + the brief-gate; the precedence law held).

READ-BACK CONFIRMED: the nine constructor sites re-read at their current bytes this sitting (the BEFORE signature verbatim at each — registry.py:103, votes.py:160/:191, tally.py:138, run_store.py:94, key_store.py:81, key_verify.py:60/:98, web.py:224; the message mints at their :115/:172/:205/:150/:108/:95/:75/:113/:229); the fence's kin re-read (session.py:60-101 — the DONE signal's own docstring naming the N818 lineage law; web.py:146-156 + :370-382 — the two import-time guards; mcp_server.py:153-170 — the pydantic validator); the four citing surfaces re-read at 491 (ci.yml:26, publish.yml:18, README.md:61/:342); the test-module header convention read at tests/test_registry.py:1-7 (the arcs-enumeration form); the design synthesis re-read (§1 the sentinel, §3 the fence, §7 the floor arithmetic). The brief-gate's ruling is the collaborator's, never this seat's.

PROVENANCE: reports/synthesize/error-design.md re-read (the unit map's rank-1, the fence, the arithmetic); reports/research/refusal-census.md (the nine sites, the 81 sites, the render inventory — read at the research sitting, re-verified at the design legs' independent sweeps); the tree's bytes read this sitting (the seven class modules' constructor regions; web.py's guards; mcp_server.py's validator; session.py's DONE signal; tests/test_registry.py's header; ci.yml + publish.yml + README.md's citing lines). No file touched; this packet report the store's only write. The brief compact returned to the dispatching surface.
