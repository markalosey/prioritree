<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/watch-census

**Route:** prioritree-maintenance (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T21:17:35Z |
| 2 | report | tansa | 2026-11-28T21:23:25Z |
## Reported by tansa — 2026-11-28T21:23:25Z

THE WATCH'S BASELINE CENSUS — tansa (探査), research/watch-census (prioritree-maintenance, 2026-11-28)

The tree-side leg of the watch's first recorded state: the declared dependency bounds vs the locked resolutions, all captured at the current bytes. READ-ONLY held; tree bytes only (no web reads, per the dispatch); no file touched; this report the packet's only store write.

1. THE DECLARED BOUNDS (pyproject.toml:16, verbatim): fastapi>=0.165.0 · httpx2>=2.16.2 · itsdangerous>=2.2.0 · jinja2>=3.1.6 · ouncemcp>=1.0.0rc3 · python-multipart>=0.0.34 · uvicorn[standard]>=0.54.0 — seven seeds at honest LOWER bounds, NO upper caps (the one-maintainer cadence); version "0.1.0" (:3, static, the sole source); requires-python ">=3.13" (:6).

2. THE LOCKED RESOLUTIONS (uv.lock): EVERY SEED PINNED AT ITS DECLARED FLOOR — fastapi 0.165.0 (:463) · httpx2 2.16.2 (:653) · itsdangerous 2.2.0 (:696) · jinja2 3.1.6 (:705) · ouncemcp 1.0.0rc3 (:970) · python-multipart 0.0.34 (:1286) · uvicorn 0.54.0 (:1733). The lock's project block (:1019-1056) carries the requires-dist mirroring the pyproject bounds verbatim (:1041-1048) — one source of truth; zero drift between declared and locked at the seeds.

3. THE BINARY TIER (uvicorn[standard], the extra's table :1744-1752): httptools 0.9.0 · python-dotenv 1.2.4 · pyyaml 6.0.4 · uvloop 0.23.0 (marker: platform_python_implementation != 'PyPy' and sys_platform != 'cygwin' and sys_platform != 'win32') · watchfiles 1.3.0 · websockets 17.4 — plus the core's click 8.5.1 (:327) + h11 0.16.0 (:558). The binary tier's first audit pass rides rikai's index leg; this census the baseline side.

4. THE TRANSITIVE SET: the lock carries 89 [[package]] blocks (prioritree at :1019-1056 + 88 resolved; the dev group pyright/pytest/ruff declared at :1033-1038). The seeds' direct edges, stanza-cited: fastapi→{annotated-doc, anyio, opentelemetry-api, pydantic, starlette, typing-extensions, typing-inspection} (:465-473); httpx2→{anyio, httpcore2 2.16.2, idna 3.20, truststore 0.10.5; httpx2-jsfetch 1.0 emscripten-only} (:655-661); itsdangerous→leaf (no deps, :694-701); jinja2→{markupsafe 3.0.4} (:707-709); ouncemcp→{fastmcp 4.2.4, jsonschema 4.26.0, pydantic 2.14.4, tiktoken 0.14.0} (:972-977); python-multipart→leaf (:1284-1291); uvicorn→{click, h11}+[standard]→the six above (:1735-1752). The hubs' edges, stanza-cited: fastmcp→fastmcp-slim[client,server] 4.2.4 (:483-485) →{mcp-types 2.3.0, platformdirs 4.14.8, pydantic[email], pydantic-settings 2.16.3, python-dotenv 1.2.4, rich 15.0.0, typing-extensions} (:495-503) + the client/server extras' full set (:509-545 — authlib, certifi, cyclopts, griffelib, joserfc, jsonref, jsonschema-path, openapi-pydantic, packaging, py-key-value-aio[filetree,memory], pyperclip, pyyaml, uncalled-for, uvicorn, watchfiles, websockets); mcp 2.3.0→{anyio, httpx2, jsonschema, mcp-types, opentelemetry-api, pydantic, pyjwt[crypto] 2.15.1, python-multipart, pywin32 (win32), sse-starlette 3.7.1, starlette 1.10.0, typing-extensions, typing-inspection, uvicorn} (:892-907); pydantic→{annotated-types 0.8.0, pydantic-core 2.50.5, typing-extensions, typing-inspection} (:1093-1098); starlette→anyio (:1628-1630); tiktoken→{regex 2026.11.19, requests 2.34.2} (:1640-1643); jsonschema→{attrs 26.1.0, jsonschema-specifications 2025.9.1, referencing 0.37.0, rpds-py 2026.9.1} (:740-745); requests→{certifi 2026.11.20, charset-normalizer 3.5.2, idna, urllib3 2.8.0} (:1468-1473); rich→{markdown-it-py 4.3.0, pygments 2.21.0} (:1483-1486). The full 89-package version inventory captured at the bytes — the watch's baseline list (the complete pairing rides the packet's return and this ledger's projection).

5. THE DIVERGENCE CLASS: NONE at the seeds — every lock equals its floor, by the metadata unit's own design ("the seven seeds at honest lower bounds >= the lock's tested values", the publish store's G-METADATA condition :318; jikko's build report names the same seven verbatim). The named residual: ouncemcp 1.0.0rc3 is a PRE-RELEASE resolved and locked — the publish record's own "rc-resolution residual named, never cured" (togo's metadata brief, the publish packets ledger); the binary tier's leaf edges (colorama, dnspython, docstring-parser, email-validator, exceptiongroup, cryptography's cffi chain) ride under the captured hubs' closures, their exact parents not individually stanza-verified this pass — named, never hidden.

6. THE TESTED CHAIN'S CITATION: the publish store's Q-publish resolution names "the ouncemcp bound >=1.0.0rc3" among the metadata whole (.plans/ideation/2026-11-28-prioritree-publish/.junro/junro.json:626); G-METADATA's condition 1 carries "the ouncemcp bound >=1.0.0rc3 explicit" (:318, the add-gate amendment at :518); shindan's risk diagnosis and hyoka's adversarial pass both pinned uv.lock:969-970 = ouncemcp 1.0.0rc3 (the publish packets ledger); THE LOCK'S OWN TESTIMONY: ouncemcp 1.0.0rc3 at :970. The tested chain and the declared floor and the locked resolution all meet at the one number.

The read-back confirmed in the return; the watch's baseline stands recorded — the tree-side half of the watch's first state, awaiting the index-side leg (rikai) for the stranger's-fresh-install truth.
