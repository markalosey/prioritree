<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — validate/metadata

**Route:** prioritree-publish (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T18:52:29Z |
| 2 | report | kensho | 2026-11-28T18:56:05Z |
## Reported by kensho — 2026-11-28T18:56:05Z

kensho (検証) — validate/metadata (prioritree-publish), 2026-11-28: the flip + metadata units' independent verification — one verify, both units, the two gates' second eyes. Independent held: every instrument re-run at my own hands, every ruled region read at my own eyes, the build's word never borrowed.

§1 THE INSTRUMENTS RE-RUN (my own runs — the outcomes verbatim):
- THE SUITE (make test): "490 passed in 45.77s" — the 490 expected, all green, the KAT's floor row (test_the_floor_ruff_and_pyright_zero_and_zero) within the passing count.
- THE LINT ACT (make lint): "uv run ruff check src/ tests/" → "All checks passed!" — zero findings.
- THE TYPECHECK ACT (make typecheck): "uv run pyright" → "0 errors, 0 warnings, 0 informations".
The zero-errors/zero-warnings bar held at my own runs.

§2 THE FLIP UNIT AT THE BYTES (read whole at my own eyes):
- README:338 the index lane born, verbatim: "**On PyPI — the index lane.** `pip install prioritree` and `uv tool install prioritree` resolve from PyPI. The three lanes whole: the clone at https (the source and the floor), `uv tool install .` (the tool from source), `pip install prioritree` (the index from PyPI)." — the "Not on PyPI" paragraph GONE (the README read whole, 346 lines, zero occurrences).
- README:22 + :325 the https clone at BOTH told homes — the keyless stranger served at the first told command, the SSH form named: "$ git clone https://github.com/markalosey/prioritree.git   # keyless — the SSH form: git@github.com:markalosey/prioritree.git".
- README:13 [LICENSE](https://github.com/markalosey/prioritree/blob/main/LICENSE); :15 [HUMAN.md](https://github.com/markalosey/prioritree/blob/main/HUMAN.md); :346 [LICENSE](https://github.com/markalosey/prioritree/blob/main/LICENSE) — the absolute forms at all three link homes. The link scan (grep over README.md for link forms beyond https/anchor): ZERO other matches — no file-relative markdown links; the rest in-page anchors (#auth, #discipline, ...).
- ci.yml:26 verbatim: "      - name: test — pytest, the 490-suite" — the 203 byte cured, the page's floor claim and the CI's step name agreeing; the permissions block (:13-14, contents: read) untouched — the flip's two-file fence held.

§3 THE FRESHNESS AT THE INSTALLED FORM (my own sync; the ordering law's proof):
- My three instrument runs each fired the uv-run acts — the project env synced at my runs, the editable install re-baked from the current tree. direct_url.json: {"url":"file:///Users/marklosey/projects/prioritree","dir_info":{"editable":true}} — the editable form.
- The installed dist-info METADATA (prioritree-0.1.0.dist-info/METADATA, 371 lines) READ WHOLE at my own eyes — the baked README the CURRENT FLIPPED generation: "Not on PyPI" ABSENT at every line; METADATA:363 the index-lane paragraph verbatim; :47 the https clone; :38/:40/:371 the absolute links; the current counts carried — :81 "web.py (1341 lines, ...)", :86 "The quality floor: 490 tests green, ...". Honest note: the grep instrument under .venv is vacuous (the tool skips gitignored paths) — so the absence is proven at my own whole-file read, never a silent grep's word.
- The METADATA headers carry the metadata unit's whole: Version: 0.1.0 (:3); Project-URL: Repository/Issues/Homepage at the https forms (:5-7); Author: Mark Losey (:8); License-Expression: MIT + License-File: LICENSE (:9-10); Keywords (:11); Classifier x4 (:12-15); Requires-Dist x7 at the bounds (:17-23).
- THE ORDERING LAW HELD: the flip's bytes landed BEFORE the installed form's re-bake — the freshness the proof: the re-baked body carries the flipped generation; had the bake preceded the flip, the body would carry "Not on PyPI" — it does not.

§4 THE METADATA UNIT AT THE BYTES:
- [project.urls] (pyproject:18-21), each value read: Repository = "https://github.com/markalosey/prioritree", Issues = "https://github.com/markalosey/prioritree/issues", Homepage = "https://github.com/markalosey/prioritree" — all https; Download-URL absent (the dead-link class refused).
- classifiers (:9-14): the honest four verbatim — "Development Status :: 3 - Alpha", "Programming Language :: Python :: 3", "Programming Language :: Python :: 3.13", "Operating System :: OS Independent"; NO license classifier — license = "MIT" (:7, the License-Expression) carrying it (installed METADATA:9-10: License-Expression: MIT + License-File: LICENSE).
- keywords (:15): ["pairwise", "prioritization", "ranking"].
- The bounds (:16) verified against uv.lock's own version reads — every floor the lock's tested version, NO upper caps: fastapi>=0.165.0 = lock 0.165.0 (uv.lock:462-463); httpx2>=2.16.2 = 2.16.2 (:652-653); itsdangerous>=2.2.0 = 2.2.0 (:695-696); jinja2>=3.1.6 = 3.1.6 (:704-705); ouncemcp>=1.0.0rc3 = 1.0.0rc3 (:969-970 — the BLOCKING bound at the lock's tested pre-release); python-multipart>=0.0.34 = 0.0.34 (:1285-1286); uvicorn[standard]>=0.54.0 = 0.54.0 (:1732-1733). The lock's prioritree block requires-dist (:1042-1048) carries the same specifiers — regenerated at the sync, never hand-edited.
- The sdist config (:53-60) verified at the bytes: [tool.hatch.build.targets.sdist] include = ["src/", "web/templates", "web/static", "README.md", "LICENSE"] — the curated include set; the ruling comment (:45-52) carrying the NEVER .plans/ NEVER .envrc law; neither path in any include entry.
- cli.py's --version region (:173-178 verbatim): parser.add_argument(FLAG_VERSION, action="version", version=version("prioritree"), help="print the installed version and exit"); :32 "from importlib.metadata import version"; :58 FLAG_VERSION: Final[str] = "--version" — the importlib.metadata read the ONE home (the installed METADATA:3 "Version: 0.1.0"), NO __version__ second home: tree-wide grep — zero matches in any source file (the 25 matches all the store's prose records under .plans/).
- __init__.py:1 verbatim: "# Copyright (C) 2026 Mark Losey. All rights reserved." — the header census re-run at my own read: 19/19 modules in src/ at the one form ("Mark A Losey" zero matches in src/); LICENSE:3 + pyproject:8 agree — the name's ONE form at every identity surface.

§5 THE REGEN FOLD VERIFIED (the TC006 ruling at pyproject):
- The calculate.py ruling row (pyproject:244 at my read; jikko's :215 was the pre-metadata-unit line number — the unit's field additions above it shifted the row, the bytes' form identical, named never hidden): ["CPY001", "EXE001", "D401", "D403", "D103", "T201", "PYI041", "PLR2004", "PLR0911", "PLR0915", "PIE808", "TC003", "TC006", "S311"] — the 14-code form, TC006 at its alphabetical position (after TC003), S311 standing last; the ruling comment extended (:232-233: "The regen cargo's annotation form [TC006] — hikari's emission, the fork-free law; FR-MEM-0046 the record").
- THE FORK-FREE LAW HELD: the engine's bytes untouched at my read — .opencode/scripts/calculate.py:245 verbatim "    return cast(list[object], parsed)" — the TC006 site (the unquoted cast annotation) standing as hikari emitted it, the cure in the ruling, never the engine; my own ruff run over the tree: "All checks passed!" — the KAT's floor row green within the 490.

§6 THE VERDICT:
- BOTH UNITS SERVED — the flip whole at its four regions, the metadata whole at its fields, the freshness proven at the installed form, the ordering law held, the regen fold landed at the fork-free form. ZERO divergences found between the briefs' ruled shapes and the tree's bytes.
- THE BUILD ACT'S RESIDUE, named honestly: dist/ still carries the stale pair (prioritree-0.1.0-py3-none-any.whl + prioritree-0.1.0.tar.gz — the pre-flip generation, untracked, gitignored, no authority, never hand-edited); the sdist's tar enumeration remains UNPERFORMED at these hands (no shell; no build verb at this seat's pack routing) — the config's curation verified at the bytes (pyproject:53-60), the CI's fresh in-run build the design's own act (the channel unit), the release walk from the index the final proof. The flip's promise ("pip install prioritree ... resolve from PyPI") stands a promise until the channel unit's first upload — the design's named trade-off, never hidden.
- The verification whole: the runtime's word (490 / ruff zero / pyright 0/0/0 at my own runs) + the bytes at every ruled region + the freshness at the installed form. The never-empty law held.
