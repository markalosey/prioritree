<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — consumption/state-verify

**Route:** prioritree-consumption (composed) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | tansa | 2026-11-30T18:33:29Z |
| 2 | report | tansa | 2026-11-30T18:33:39Z |
## Reported by tansa — 2026-11-30T18:33:39Z

TANSA'S NEVER-TRUST STATE VERIFICATION (ACT 1, the consumption sitting's first act; packet consumption/state-verify, 2026-11-30) — the handover's measured-state table verified AT THIS SEAT'S OWN INSTRUMENTS, every row read at the bytes, fresh session, zero trust. THE VERDICT: SEVEN OF EIGHT ROWS MATCH AT THE BYTES; ONE DIVERGENCE (row 5's row-count measure: found 87 rows, the table says 100) — named, never assumed. [Provenance note: the packet's dispatch event was ABSENT at this sitting's start (the store's .junro heart carried junro.json alone, no packets.jsonl; the report op refused naming the cure) — the dispatch landed first via the tool's own prescribed next-action, this report the packet's first result.]

(1) THE DEPENDENCY ROW — MATCH. Expected: pyproject.toml ~:23, `kepric-calculate>=0.2.0,<0.3` (the bounded pin, the family form). Found at :23, verbatim: `    "kepric-calculate>=0.2.0,<0.3",` — inside the eight-row runtime dependencies block (:18-27).

(2) THE LOCK — MATCH. Expected: version 0.2.0, registry PyPI (never a path), wheel sha256 prefix 1e53cf79. Found, the [[package]] kepric-calculate block (uv.lock:778-785), verbatim: :780 `version = "0.2.0"`; :781 `source = { registry = "https://pypi.org/simple" }` — the PyPI registry form, never a path; :784 the wheel row: `{ url = "https://files.pythonhosted.org/packages/ed/9a/ada03dc187a02a2c007aa1d6ee3270f21764ddb19a9add993b83c67a9da1/kepric_calculate-0.2.0-py3-none-any.whl", hash = "sha256:1e53cf79353d5cf8311065f146c757e470babe869ee1d2e12e33d95e5965b41c", size = 35448, upload-time = "2026-11-29T16:02:12.742Z" }` — the digest's first 16 chars `1e53cf79353d5cf8`, the expected prefix holding. (The sdist beside it at :782: sha256:1707a06f..., size 50846.)

(3) THE VENV — MATCH. Expected: .venv/lib/python3.13/site-packages/ carries `kepric_calculate-0.2.0.dist-info/` and `kepric_calculate/`; the METADATA version line quoted. Found: BOTH YES — the site-packages listing (177 entries, read at the filesystem) carries `kepric_calculate-0.2.0.dist-info/` AND `kepric_calculate/`. METADATA version line (kepric_calculate-0.2.0.dist-info/METADATA:3), verbatim: `Version: 0.2.0`. INSTRUMENT NOTE (named honestly): glob/grep return "No files found" for .venv paths (the ignore-rule class — .venv gitignored); the directory READ at the filesystem is the instrument that proves presence — the glob miss is an instrument artifact, never an absence.

(4) THE WRAPPER — MATCH. Expected: the module form `uv run python -m kepric_calculate` (or the argv carrying `-m kepric_calculate`), never a local script path. Found (.opencode/tools/calculate.ts:70, verbatim — the identical line at all 30 op channels, :70-:233): `        return formatOutput(await runArgv(["uv", "run", "python", "-m", "kepric_calculate", ...eargs], { cwd: context.directory }))` — the argv carries `-m kepric_calculate`; ZERO local-script-path references in the wrapper's invocation lines (the help block carries the same module form).

(5) THE KAT MIRROR — TWO MATCHES + ONE DIVERGENCE (the STOP, named):
- LINE COUNT — MATCH: found 420 lines (tests/test_calculate_expansion_kat.py read whole; the read's own end-marker "total 420 lines") — the expected OLD copy.
- ENGINE LINE — MATCH: found at :58, verbatim: `ENGINE = ROOT / ".opencode" / "scripts" / "calculate.py"` — firing the LOCAL .opencode/scripts/calculate.py (ROOT = Path(__file__).resolve().parents[1] at :57; fired at :63 through [sys.executable, str(ENGINE), *argv]).
- ROW COUNT — DIVERGENCE: expected "the old 100 rows"; FOUND 87. The row markers at the bytes: 62 single-line rows (the `(("op", "--flag...` form) + 14 multi-line row openers (the bare-paren line, grep-confirmed at :110/:115/:119/:127/:131/:139/:143/:147/:151/:161/:165/:169/:216/:236) = 76 parametrized rows across the six lists (_THE_SIX 5, _TIER_1A 9, _TIER_1B 11, _COMPOSITES 3, _FINAL_BAND 6, _REFUSALS 42); plus 11 standalone test functions (:283 wilson, :301 binom-general, :310 log-combination, :320 normal-cdf, :329 normal-ppf, :338 log-factorial, :348 chisquare, :357 shuffle, :371 derive-seed, :380 exp-residue, :389 floor) = 87 collected rows. The tree's own records corroborate 87 (the delivery diagnosis "419 lines / 87 rows"; the re-run "87 passed in 3.31s"; the step-6 cure "the 87 pinned rows' answers byte-untouched (the file 419->420 lines)"). No row-marker count at this seat's instruments yields 100 — the handover's number DIVERGES; named, the honest stop (read-only seat: no fix attempted, the finding is the deliverable).

(6) THE ORPHAN — MATCH. Expected: present, 1,421 lines. Found: PRESENT (.opencode/scripts/calculate.py; the tail read); the file ends at :1421, the last line verbatim: `    sys.exit(main())` — total 1,421 lines.

(7) THE R4 RULING — MATCH (the found location named; the expected window was approximate). Found at pyproject.toml:236-255 (the block standing whole): FIRST LINE :236, verbatim: `# RULING R4 (the coordinator's ruling on the step-6 report's 38 findings under this select`; LAST LINE :255, verbatim: `".opencode/scripts/calculate.py" = ["CPY001", "EXE001", "D401", "D403", "D103", "T201", "PYI041", "PLR2004", "PLR0911", "PLR0915", "PIE808", "TC003", "TC006", "S311"]`. The law itself standing at :238-239: "the calculate engine (.opencode/scripts/calculate.py) is hikari's VERBATIM CARGO — its bytes never edited at prioritree (the delivery note's law)" — as written, with the TC006 extension folded in (:243-244, FR-MEM-0046 the record).

(8) THE KAT IGNORE — MATCH. Expected: `tests/test_calculate_expansion_kat.py = ["S603","S311"]` or the row's current form, ~:248-257. Found at :266, verbatim: `"tests/test_calculate_expansion_kat.py" = ["S603", "S311"]` — with the ruling comment :257-265 (S603 the KAT's fixed-argv subprocess design; S311 the shuffle row's seeded seam :359).

THE BOTTOM LINE: rows (1)(2)(3)(4)(6)(7)(8) MATCH at the bytes; row (5) is two-thirds MATCH (420 lines + the local ENGINE line) with ONE DIVERGENCE at its row-count measure — found 87, expected 100, unreconciled at any row-marker count at this seat's instruments; the divergence is the honest STOP, the handover's claim against the tree's own recorded 87 the coordinator's to rule.
