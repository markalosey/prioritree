<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — build/metadata

**Route:** prioritree-publish (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T18:42:21Z |
| 2 | report | jikko | 2026-11-28T18:51:40Z |
## Reported by jikko — 2026-11-28T18:51:40Z

build/metadata — jikko, 2026-11-28: the three file-units landed (one patch, 6 hunks, zero findings); the floor green; the build act refused by the hands, named below.
1. pyproject.toml the fields whole — urls verbatim (:18-21): Repository = "https://github.com/markalosey/prioritree", Issues = ".../issues", Homepage = the repo; classifiers verbatim (:9-14): "Development Status :: 3 - Alpha" + "Programming Language :: Python :: 3" + "... :: 3.13" + "Operating System :: OS Independent" (NO license classifier); keywords (:15): ["pairwise", "prioritization", "ranking"]; the seven bounds at the lock's floors, no upper caps (:16): fastapi>=0.165.0, httpx2>=2.16.2, itsdangerous>=2.2.0, jinja2>=3.1.6, ouncemcp>=1.0.0rc3, python-multipart>=0.0.34, uvicorn[standard]>=0.54.0; the sdist config verbatim (:53-60, the ruling comment carried per the tree's named-ruling discipline): include = ["src/", "web/templates", "web/static", "README.md", "LICENSE"] — NEVER .plans/, NEVER .envrc.
2. cli.py the --version region verbatim (:173-178): parser.add_argument(FLAG_VERSION, action="version", version=version("prioritree"), help="print the installed version and exit") — the importlib.metadata read the one home (pyproject:3), NO __version__ anywhere (grep zero); the flag's answer verified at the installed metadata's own bytes (dist-info METADATA:3 "Version: 0.1.0" — the live console run unlivable at this no-shell seat, named).
3. __init__.py:1 aligned verbatim: "# Copyright (C) 2026 Mark Losey. All rights reserved." — the header census 19/19 at the one form ("Mark A Losey" extinct in src).
4. THE FLOOR, three acts verbatim: ruff "All checks passed!"; pyright "0 errors, 0 warnings, 0 informations"; the suite "490 passed in 44.32s" — 490 expected, all passing.
5. THE BUILD ACT REFUSED BY THE HANDS, honestly: no shell at this seat, the Makefile's 13 targets carry no build verb (uv build is uv's own, unlivable — the walks' precedent, evaluation/walks.md §(a)); dist/ stands unrebuilt (the prior hands' stale artifacts, untracked, no authority). Verification (a) refused with it — no fresh tar to enumerate (the config's curation verified at pyproject:53-60). Verification (b) LIVED at the installed form: the sync riding the floor's uv-run acts regenerated the editable dist-info from the current tree — the baked README the CURRENT flipped generation ("Not on PyPI" ABSENT at the Install section read whole; METADATA:363 the index-lane paragraph; 1341 at :81, 490 at :86), the new fields (urls/classifiers/keywords/bounds) present at its bytes.
6. uv.lock regenerated at the sync, never hand-edited (uv.lock:1041-1048 the seven bounded requires-dist).
NOT done: the dist/ rebuild (uv build) + the sdist's tar enumeration — the hands' limit named, never papered; the publish's fresh in-run build remains the channel unit's own act (the design's cure 6).
