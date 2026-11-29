<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — build/refusal-idiom

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T01:38:51Z |
| 2 | report | jikko | 2026-11-29T01:56:58Z |
## Reported by jikko — 2026-11-29T01:56:58Z

THE REFUSAL-IDIOM BUILD'S COMPLETION REPORT — jikko (実行), packet build/refusal-idiom, route prioritree-error-teaching, 2026-11-29 session. The brief landed whole: the keyword-only sentinel at all nine constructors + the machine check + the parametrized pin + the four-surface fence — ONE PATCH, ONE PURPOSE (the transport law held). The floor green at 501 on the first post-patch run.

THE PATCH'S FILES LIST (applied — 11 files, 14 hunks; the brief §6's own enumeration):
1. src/prioritree/registry.py:103 — the sentinel at RegistryRefusedError.
2. src/prioritree/votes.py:160 + :191 — VotesRefusedError + SupersedeRefusedError.
3. src/prioritree/tally.py:138 — TallyRefusedError.
4. src/prioritree/run_store.py:94 — StoreRefusedError.
5. src/prioritree/key_store.py:81 — KeyStoreRefusedError.
6. src/prioritree/key_verify.py:60 + :98 — KeyVerifyError + KeyScopeError.
7. src/prioritree/web.py:224 — CsrfRefusedError.
The signature at all nine: `def __init__(self, *, expected: str, found: str, next_action: str) -> None:` — ONLY the signature lines changed (the field assignments, the message mints, the _prefix constants, the docstrings all stand); ZERO call-site edits (the premise verified at my own greps this sitting: 90 matches across src = 9 defs + 81 constructions, all keyword at the spot-checks; zero test-file constructions of the nine).
8. tests/test_refusal_idiom.py — NEW (85 lines): the machine check `test_refusal_vocabulary_complete` (Path resolution to src/prioritree, .rglob("*.py"), the nine-name regex with \b boundaries + the definitions matching, set equality against the expected nine, the failure message carrying the symmetric difference, the fence's exclusions named in the docstring: ExhaustedQueue OUT [the DONE signal, the N818 law], the two import-time RuntimeErrors OUT [stdlib carriers, pre-surface], the pydantic ValueError OUT [the substrate's grammar], the internal guard raises OUT [never stranger-facing]) + the parametrized pin `test_refusal_constructors_reject_positional` (nine rows, each positional construction rejected with TypeError, the "positional argument" substring asserted) + the five-field module header per the brief §4 verbatim.
9. .github/workflows/ci.yml:26 — the 491-suite → the 501-suite.
10. .github/workflows/publish.yml:18 — the same.
11. README.md:61 + :342 — the floor clauses 491 → 501 (one glyph each; :342's other numbers — the dates, the cell counts — untouched).

THE FLOOR (all three instruments, this sitting, after the patch):
- the suite: "501 passed in 41.32s" — the count verbatim "501 passed"; the arithmetic exact (491 + 1 machine check + 9 pin rows).
- ruff: "All checks passed!" — zero findings.
- pyright: "0 errors, 0 warnings, 0 informations" — 0/0/0.

THE MACHINE CHECK'S OWN RUN GREEN: the scan arc passed within the 501 — the vocabulary closed at the nine (found == expected; no missing, no unexpected), the audit guarantee mechanical at the floor.

THE FENCE'S FOUR READ-BACKS (each surface's new line, quoted at this sitting's reads):
1. .github/workflows/ci.yml:26 — `      - name: test — pytest, the 501-suite`
2. .github/workflows/publish.yml:18 — `      - name: test — pytest, the 501-suite`
3. README.md:61 — `Runtime dependencies: seven — `fastapi`, `httpx2`, `itsdangerous`, `jinja2`, `ouncemcp`, `python-multipart`, `uvicorn[standard]` (`pyproject.toml`). The quality floor: 501 tests green, pyright clean, ruff clean.`
4. README.md:342 — the Status line's floor clause now `The quality floor: 501 tests green, pyright clean, ruff clean.` — the line's other numbers untouched (re-read and confirmed).
The sentinel's own read-back: the grep for the keyword-only form across src returns EXACTLY nine matches at the brief's nine sites (key_verify:60/:98, votes:160/:191, tally:138, key_store:81, web:224, registry:103, run_store:94).

THE DETOUR, HONESTLY (cured in-turn; nothing landed from the refused attempt): the first patch call was REFUSED mid-apply at key_verify.py — both of that file's hunks had dropped the blank line between the docstring's closing `"""` and the `def` (the file carries blanks at :59/:97), shifting my pre-image by one line against the load-bearing line numbers; the strict checksums refused, the transaction REVERSED (zero changes landed). The file re-read at the true bytes, the two hunks corrected (@@ -57,7 and @@ -95,7 with the blank context lines carried), the whole patch re-issued — APPLIED clean. The second mis-hunk class caught by the checksums in as many builds; the tool's discipline doing its work.

CHOICES MADE (conservative, reported): (i) `import re` added to the new test module — the brief §3's import list names pathlib/typing.Final/pytest/the nine classes but NOT re, while §2's ruled regex (`rf"\b(...)\s*\("`) requires it; the ruled mechanics win, the import noted here; (ii) the pin's parametrize landed as the wrapped literal list (the brief §3's one-line form is 204 chars, past the tree's 120 line-length — the brief's own §2 heading rules the bodies "the design's shape, the file's own idiom"; the wrap follows test_cli.py:135-142's standing form) with the nine classes in the brief's order; (iii) the scan cites `_FAMILY` (the brief's own regex names it), annotated `Final[tuple[type[Exception], ...]]` per the import list's typing.Final; (iv) the scan's assert message carries both symmetric-difference legs verbatim per §2 (`unexpected={sorted(found - expected)}`, `missing={sorted(expected - found)}`).

THE COUNT, HONESTLY: the dispatch's "12 FILES" against the brief §6's own enumeration — 7 class modules + 1 new test + 2 workflows + 1 README = 11 paths; the landed set matches the brief's enumeration exactly (11 files applied).

GAPS FOUND: none beyond the refused-then-cured mis-hunk — no findings at the apply, none at ruff, none at pyright, no test failures.

WHAT WAS NOT DONE (the honest bounds): the version field UNTOUCHED — pyproject:3 stands "0.1.0" (read this sitting, never edited; 0.2.0 fires at the close per the design's release ruling, never this unit's act); NO release fired; zero ignore comments (the sentinel is enforcement, never an ignore); kensho's independent re-run NOT done — this seat never verifies its own work; G-REFUSAL-IDIOM's kensho leg stands open at the gate.

PROVENANCE: the brief read first (reports/synthesize/refusal-idiom.md whole — the signature, the nine sites, the machine check's mechanics, the pin, the fence's pairs); the design ground re-read (error-design.md §3 the fence + §7 the unit map; recommendation.md rank-1; adversarial.md §2a; refusal-census.md §1-§5); the nine sites + the fence surfaces read at the current bytes before the patch; the zero-positional-caller premise verified at my own greps (90 matches = 9 defs + 81 keyword constructions; zero test constructions); one patch applied (11 files, 14 hunks, after one refused transaction reversed and cured); the floor run (501 passed; ruff zero; pyright 0/0/0); the nine sentinel lines + the four fence surfaces read back at the bytes. The disk is the truth.
