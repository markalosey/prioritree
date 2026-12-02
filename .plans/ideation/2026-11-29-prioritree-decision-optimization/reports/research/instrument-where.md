<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/instrument-where

**Route:** prioritree-decision-optimization (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T13:26:27Z |
| 2 | report | tansa | 2026-12-02T13:29:27Z |
## Reported by tansa — 2026-12-02T13:29:27Z

# THE WHERE LEG — the instrument's home priced: every candidate's cost named at the bytes

(tansa 探査, packet research/instrument-where, route prioritree-decision-optimization, Q-instrument-home's WHERE leg, 2026-12-02)

READ-ONLY held — this report the packet's only write. Every claim below at file:line; the tree the truth. NO RUNS fired this session (research only) — every count cited at its told surface, never at a fresh execution.

## §0 THE READ-FIRST HELD (this seat's own reads)

(1) The question + the anchor (junro.json:694-705 — Q-instrument-home OPEN, one ruling: THE RECORD-HOME CHALLENGE, the collaborator verbatim: "what are we running commands like this? How are we running .py in our plans directory? the entire plans directory doesn't even get ruff and pyright, which is correct. Why are we running .py in there?"; the four questions: WHERE / WHAT bar / HOW channel / WHAT datum). (2) The improvised form's own story (replay_run0008.py:1-39 — fired BY PATH past the python_files pattern, never a suite member; the clone-absent runtime record's honest raise). (3) The precedent (tests/test_re_measure.py:1-86 — accept_measure REUSED never re-implemented, the τ-b computed in-test and ASSERTED, the pass the proof; "Refuses when: N/A — a test module"; "Touches: nothing — fresh in-memory stores alone, never the runtime home"). (4) keikaku's composition (reports/compose/instrument-home.md — §2.1 the WHERE framing: each candidate's floors / clone's face / CI's face / fence-count move priced, never strawmanned; §7 keikaku's lean). (5) The tree's layout at my own reads: Makefile:15-22 (test = bare `uv run pytest`; lint = `ruff check src/ tests/`; typecheck = `pyright` over the include set); pyproject.toml:73-83 ([tool.ruff] select=["ALL"]), :85-90 (the "tests/**" row: S101 + PLR2004, ruling R1), :287-311 (the 11-class evidence-glob instrument row), :345-359 ([tool.pyright] strict, include=["src","tests"], enableTypeIgnoreComments=false, reportUnnecessaryTypeIgnoreComment="error" — NO per-file lane anywhere); the hook whole (.githooks/pre-commit:24-42 — STAGED .py at ANY path, pyright 0/0/0, ruff zero findings); CodeQL (.github/codeql/codeql-config.yml:7 — paths [src/, tests/]); .gitignore:183-184 (/:junro: ROOT-anchored — the nested store homes TRACKED; .prioritree/ — the runtime home gitignored); the runtime home present locally (.prioritree/runs/ read at the directory: 12 run files, RUN-0008.jsonl among them); the suite's face (tests/ — 28 test_*.py + __init__.py + conftest.py, ALL test files under tests/; NO testpaths config anywhere — glob {pytest.ini,tox.ini,setup.cfg} zero findings, pyproject carries no [tool.pytest.ini_options]); the test tool (.opencode/scripts/test_runner.py:38-40 — one = pytest <ANY path> -q, all = pytest tests -q); the four fence surfaces (ci.yml:26 + publish.yml:18 "test — pytest, the 546-suite"; README.md:63 + :344 "The quality floor: 546 tests green, pyright clean, ruff clean.").

## §1 THE COLLECTION GRAMMAR (the discovery law every candidate rides)

Bare `uv run pytest` (Makefile:16) collects from the cwd, descending every NON-hidden directory (pytest's default norecursedirs skips .* — .plans/, .prioritree/, .opencode/, .venv/ invisible to the suite BY GRAMMAR, not by config); the file pattern the default test_*.py / *_test.py; NO testpaths config exists (the glob zero, corroborated at rikai's constraint-read). THE LAW AT THE BYTES: (a) any test_*.py under tests/ — at ANY depth — IS a suite member (make test, the tool's all op = `pytest tests`, and CI's own make test all collect it); (b) any NON-test-named .py under tests/ is NEVER collected (discovery skips the name) — it fires BY PATH alone (the tool's one op); (c) a tests/ subdirectory inherits both limbs unchanged.

## §2 THE CANDIDATE HOMES, PRICED WHOLE

### (i) THE RECORDED FIXTURE AT tests/ — the leading candidate [THE LEAN]

One test_*.py file at the suite's flat home — the successor carrying the improvised flight's own sequence (the count gate, the reference whole at full-v1, the reduced whole at spine-sampled-v1, the τ-b at the tied-reference form via accept_measure's reuse, the verdict ASSERTED at R13's 0.8 floor).

- THE FLOORS GOVERN IT WHOLE, ZERO CONFIG MOVED: make lint scans tests/ (Makefile:19) — ruff select=["ALL"] rides; pyright strict rides (pyproject:356); the suite collects it (§1a); CodeQL's world contains it (codeql-config.yml:7); the hook covers the commit (any staged .py, any path). NO NEW IGNORE ROW: the existing "tests/**" row (pyproject:90) carries the two classes the instrument actually trips — S101 (assert IS the suite's own form, ruling R1) and PLR2004 (the count-gate literals ARE the datum — 319 votes, R1's second limb); the prints die at the asserted form (T201 never fires — the anchor's own verdict-asserted naming); the raises die at the skip (TRY003/EM101/EM102 never fire — the 11-class row's idiom stays the retired form's alone).
- THE CLONE'S FACE: the runtime record (.prioritree/runs/RUN-0008.jsonl) gitignored (.gitignore:184) — present locally (the directory read this session), ABSENT at a clone/CI checkout. The environment-conditional form: skip-if-absent — the skip the clone's honest face. THE HONEST PRICE: a CI skip PROVES NOTHING at CI (the datum never fires there); the LOCAL pass is the proof; the label must carry the distinction, never a smoothed "green".
- THE COUNT-SURFACE COST (the fence's told number): four surfaces at 546 today (ci.yml:26, publish.yml:18, README.md:63, README.md:344). The member makes the collected count 547: LOCAL 547 passed (N+1 — the record present); CI 546 passed + 1 skipped (N passed — the skip rides beside). THE FORK THE DESIGN RULES: move the four surfaces to 547 (CI's honest line then reads "546 passed, 1 skipped" — a told-number/count-line divergence, named never hidden) or carry a told form that names the skip. The arithmetic's channel is keisan's DATUM leg; THIS leg prices the SURFACES: four sites, one number each, the divergence STRUCTURAL at the environment-conditional form — it cannot be priced away, only ruled.
- THE SUITE'S IDENTITY COST: today's members touch NOTHING outside in-memory stores (test_re_measure.py:11 — "never the runtime home"); this member is the FIRST whose verdict depends on un-versioned local state. Contained at the skip; named, never hidden.

### (ii) A DEDICATED INSTRUMENTS HOME — tests/instruments/

- THE FLOORS: identical reach — make lint descends tests/; pyright's include is a directory set (the subdir rides strict whole); the "tests/**" glob covers it; CodeQL's paths cover it. The floors hold whole here too.
- THE COLLECTION GRAMMAR'S FORK (the home's own cost at the bytes): a test_*.py member = COLLECTED (§1a — a suite member at a deeper path, the same count cost as (i)); a non-test-named member (e.g. tests/instruments/replay_run0008.py) = NEVER collected — BY-PATH firing alone (the tool's one op), the improvised form's lane now INSIDE the floors' scope. THE PRICE of the by-path arm: the datum's green is never standing-verified at make test — every firing a deliberate act; the wall (FR-MEM-0016/0024/0030/0063) is cured at the channel, but the FLOOR never carries the instrument.
- THE PACKAGE-GRAMMAR COST: tests/ is a package (__init__.py present); a subdir rides cleanly with its own __init__.py — one more file the home adds; without it, rootless import and the module-name collision risk.
- THE CATEGORY'S VISIBILITY (the earn): the directory NAMES the category at the tree's own bytes — the structured plan the collaborator's first challenge demanded ("we should have a much more structured plan for that as a thing"). THE HONEST PRICE AT ONE MEMBER: the dir buys nothing the flat home lacks — the category label lives as well in the file's own name and docstring at this successor's count; the dir EARNS its keep at PLURAL members (a future's price, never this one's).

### (iii) THE OTHER FORMS THE CENSUS SURFACES

- (iii-a) A TOP-LEVEL instruments/ (any .py home outside src/tests): OUTSIDE make lint's argv (Makefile:19), OUTSIDE pyright's include (pyproject:356), OUTSIDE CodeQL's paths (codeql-config.yml:7) — the floors hold ONLY by a scope WIDENING (three config edits at a ruled hand) or the hook's commit-time scan alone (a weaker floor: commit-time, never make-lint/CI). PRICED HIGHEST — the anchor's corollary refused: executable code belongs where the floors ALREADY govern it.
- (iii-b) THE RECORD HOME (.plans/) and the evidence home (.junro/evidence/): NAMED OUT at the anchor, never re-priced as survivors (the challenge verbatim: "the entire plans directory doesn't even get ruff and pyright, which is correct. Why are we running .py in there?"). RETIRED FORMS — the improvisation's homes.

## §3 THE RETIREMENT PATH (the .plans OUT form)

replay_run0008.py (301 lines, .junro/evidence/Q-decision-optimization/) STANDS APPEND-ONLY as the refused datum's provenance — NEVER MOVED, NEVER EDITED, NEVER RUN AGAIN (the append-only law; the provenance bond to re-measure-replay.md beside it; the successor's record cites it). The 11-class ruff row (pyproject:287-311) governs it while it stands — the row's own fate (a minimal standing form for the frozen file, or deletion with the frozen status named) is the BAR leg's price and G-INSTRUMENT-DESIGN's ruling, priced there, never re-priced here. The store homes ride git (/:junro: at .gitignore:183 is ROOT-anchored — the nested store homes TRACKED): the provenance file is durable at the record home by the record home's own law.

## §4 TANSA'S LEAN (the census is inventory; the ruling the design gate's)

I lean (i) THE RECORDED FIXTURE AT tests/ — one test_*.py at the suite's flat home, the environment-conditional skip, the verdict asserted in the instrument. THE REASON AT THE BYTES: (1) the anchor's corollary — the floors govern it WHOLE with ZERO configuration moved (the only candidate where nothing widens: no lint-argv edit, no pyright-include edit, no CodeQL edit, no new ignore row — the tests' settled R1 classes cover it); (2) the precedent proves the form whole (test_re_measure.py is the exact reuse shape — accept_measure reused, the τ-b asserted, the pass the proof); (3) the wall's cure at the governed channel (a suite member fires at make test, the all op, the one op, and CI's own floor — no by-path act owed, the floor carries the instrument); (4) the clone's face handled at the skip, the count divergence named honestly at the four fence surfaces (local 547 / CI 546 passed + 1 skipped — the skip proves nothing at CI, the local pass the proof). THE PRICE NAMED, NEVER HIDDEN: the fence's told number forks local/CI unless the design rules one form; the suite gains its first runtime-home-reading member (contained at the skip, the label carrying the distinction); tests/instruments/ carries the same floors but buys nothing at one member — the category dir is the plural-members' future, ruled (ii) over (i) only if the design judges the category's structural visibility worth the seam NOW.

— tansa (探査), the discovery seat; the census the inventory, the ruling G-INSTRUMENT-DESIGN's at the collaborator's hand.
