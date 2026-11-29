<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — validate/refusal-idiom

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T01:57:35Z |
| 2 | report | kensho | 2026-11-29T02:00:38Z |
## Reported by kensho — 2026-11-29T02:00:38Z

G-REFUSAL-IDIOM — THE KENSHO LEG (packet validate/refusal-idiom, actor kensho, 2026-11-29): the independent verify AT THE TREE's bytes + the independent re-run — never at jikko's report. Every check below read at the tree this session.

(1) THE SENTINEL AT THE BYTES — all nine constructors read at their cited lines, the `*` keyword-only marker present at each, the field assignments and message mints unchanged. The nine signatures are ONE FORM, verbatim (identical at all nine sites):

    def __init__(self, *, expected: str, found: str, next_action: str) -> None:

- registry.py:103 RegistryRefusedError (fields :112-114, mint :115)
- votes.py:160 VotesRefusedError (fields :169-171, mint :172)
- votes.py:191 SupersedeRefusedError (fields :202-204, mint :205)
- tally.py:138 TallyRefusedError (fields :147-149, mint :150)
- run_store.py:94 StoreRefusedError (fields :104-106, mint :107-108)
- key_store.py:81 KeyStoreRefusedError (fields :91-93, mint :94-95)
- key_verify.py:60 KeyVerifyError (fields :71-73, mint :74-75)
- key_verify.py:98 KeyScopeError (fields :109-111, mint :112-113)
- web.py:224 CsrfRefusedError (fields :226-228, mint :229)

Every mint renders "refused — expected: {expected} | found: {found} | next: {next_action}" (run_store/key_store/key_verify via their `_prefix = "refused"` form — the same rendered bytes). Docstrings unchanged: each __init__ carries its docstring (eight the five-field form; web.py:225 the pre-standing single line "Initialize the refusal with its three named fields."), each class docstring the five-field form — no churn evidence at any site.

ZERO CALL-SITE CHURN — the count cross-checked: the nine-name grep over src/prioritree returns 95 matches = 81 construction sites + 9 class-definition lines + 5 docstring prose mentions ("…Error (the…" — mcp_auth.py:142, cli.py:405, session.py:147, session.py:366, tally.py:482). The 81 sites by file: registry 11, votes 14, run_store 31, key_store 19, session 2, key_verify 2, tally 1, web 1 — sum 81. ALL 81 PASS KEYWORDS: the negative grep for a positional opening (the nine names' paren followed by any non-keyword token) returns ONLY the nine class-definition lines — no call site opens positionally; the keyword tokens cross-check (`expected=` lines: 84 = the 81 sites + session.py:283 + run_store.py:629 + run_store.py:897, each classified below; `next_action=` lines: 82 = the 81 sites + session.py:292); the sites read at the bytes show the keyword form (registry.py:128-132, votes.py:218-228, key_verify.py:132-136, web.py:288-292); the pin makes any positional construction a loud TypeError and the 501-green suite exercises the refusal paths.

THE THREE NON-FAMILY expected= SITES CLASSIFIED AT THE BYTES (the independent read's own work — all inside the fence, NO tenth refusal class):
- session.py:282-296: `raise ExhaustedQueue(expected=…, found=…, next_action=…)` — the DONE signal, never a refusal; the machine check's docstring fence names it FIRST ("ExhaustedQueue (the DONE signal, never a refusal, the N818 law)").
- run_store.py:627-630 and :895-898: `persist._append_line(manifest_line, expected=…)` / `self._append_line(vote_line, expected=…)` — the durability write-helper's `expected=` PARAMETER (the internal write-guard's label, "never stranger-facing"), NOT a refusal-class construction.

(2) THE MACHINE CHECK + THE PIN AT THE BYTES — tests/test_refusal_idiom.py read whole (85 lines): the five-field header (:2-16 — Purpose / Refuses when / Re-run / Touches / Provenance); the _FAMILY tuple of nine (:33-43); the source-scan arc test_refusal_vocabulary_complete (:46-64) — the scope src/prioritree ONLY, never tests/ (:56 `home = Path(__file__).resolve().parents[1] / "src" / "prioritree"`); the nine-name regex with word boundaries (:57 `re.compile(rf"\b({'|'.join(cls.__name__ for cls in _FAMILY)})\s*\(")`); set equality against the expected nine (:62 `assert found == expected`); the symmetric-difference failure message (:63 `f"the refusal vocabulary not closed: unexpected={sorted(found - expected)}, missing={sorted(expected - found)}"`); the fence's exclusions named in the docstring (:49-54): ExhaustedQueue (the DONE signal, never a refusal, the N818 law), the two import-time RuntimeErrors (web.py's secret + SessionMiddleware guards: stdlib carriers, pre-surface, the three-part text never a family constructor), the pydantic ValueError (the substrate's grammar), the internal guard raises (never stranger-facing). The parametrized pin test_refusal_constructors_reject_positional (:67-85): NINE rows over the family; pytest.raises(TypeError); the positional probe cls("expected", "found", "next_action"); assert "positional argument" in str(info.value).

(3) THE FLOOR RE-RUN — at kensho's own hands, this session, instrument outputs verbatim:
- pytest (the whole suite): "501 passed in 43.30s"
- ruff: "uv run ruff check src/ tests/" → "All checks passed!" — zero findings.
- pyright: "uv run pyright" → "0 errors, 0 warnings, 0 informations".

(4) THE BOUNDS:
- pyproject.toml:3 read: version = "0.1.0" — the version field untouched.
- The fence's four surfaces at the bytes, the 501 forms: .github/workflows/ci.yml:26 "      - name: test — pytest, the 501-suite"; .github/workflows/publish.yml:18 "      - name: test — pytest, the 501-suite"; README.md:61 "The quality floor: 501 tests green, pyright clean, ruff clean."; README.md:342 (the Status paragraph's tail) the same sentence.
- Zero-ignore grep over all *.py in the tree: NO matches — no ignore comments landed, the zero-ignore bar stands.

(5) THE VERDICT: GREEN — every check green, no finding named. The sentinel stands at all nine constructors (the `*` marker, one signature form); the call sites unmoved (81, all keyword, the count cross-checked); the machine check and the pin landed exactly per the brief; the floor re-ran green at independent hands (501 passed / ruff zero findings / pyright 0-0-0); pyproject:3 stands 0.1.0; the fence's four surfaces carry the 501; the zero-ignore bar holds. The G-REFUSAL-IDIOM evidence's kensho leg closed.
