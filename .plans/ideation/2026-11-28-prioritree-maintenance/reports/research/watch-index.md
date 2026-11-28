<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/watch-index

**Route:** prioritree-maintenance (executing) | **Events:** 4 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T21:17:35Z |
| 2 | report | rikai | 2026-11-28T21:26:20Z |
| 3 | result | shinko | 2026-11-28T21:51:31Z |
| 4 | report | shinko | 2026-11-28T21:51:31Z |
## Reported by rikai — 2026-11-28T21:26:20Z

THE INDEX READ — rikai (理解), packet research/watch-index (route prioritree-maintenance, 2026-11-28)

## THE PRIMARY ACT WALLED — NAMED FIRST

The web grant is ABSENT at this seat; the index-side leg returned ZERO BYTES. Evidence at the seat's own surface: (1) the seat's pack routing carries NO web verb — calculate, friction, glob, grep, junro (packet report), lifecycle (log/output/status), prioritree (census/next/tally), read, test — no fetch/search/extract among them; (2) list_mcp_resources + list_mcp_resource_templates, run at this session: hikari-prod is the ONLY connected MCP server — two resources (ui://deliverable/view, a STATIC data-free UI shell; hikari://v1/proven-surface, the capabilities manifest) + one template (hikari://deliverable/{spec}, a render-spec channel) — no URL-reading surface; (3) the read tool is local-filesystem only. NOT read: https://pypi.org/pypi/ouncemcp/json, https://pypi.org/pypi/prioritree/json, and every transitive-set JSON. NO corpus-knowledge substitutes issued (the fail-fast law, the FR-MEM-0003/0004 precedent): what ouncemcp resolves TODAY is refused, never guessed.

The wall is data, and it is cataloged: FR-MEM-0002 (2026-11-19, the packs' ruled base surface "no web search/fetch" — the same hikari-prod-only listing) is this wall's class; FR-MEM-0003 through -0008 record the sibling seat that DOES carry a web verb (web.ts) credential-walled at the TAVILY/CONTEXT7 keys — this seat is graver: no web verb exists at all, the refusal fires at the grant, not the credential.

## (A) OUNCEMCP'S INDEX STATE VS THE TESTED RC3 FLOOR

The tree's tested floor (on disk, verbatim): pyproject.toml:16 declares ouncemcp>=1.0.0rc3; uv.lock:969-970 pins ouncemcp 1.0.0rc3 (registry pypi.org/simple). The pinned rc3 artifacts' own recorded upload-times at the lock: wheel 2026-11-16T17:59:03.926Z (uv.lock:980), sdist 2026-11-16T17:59:05.385Z (uv.lock:978) — the LAST RESOLUTION's record of when those bytes landed, never today's index state. What rc3 pulls, per the lock's resolution: fastmcp, jsonschema, pydantic, tiktoken (uv.lock:972-977).

The index leg — REFUSED: the latest release's version, its upload date, the release list's recent entries, the stable >=1.0.0-past-rc3 question, the latest's requires_dist — NONE nameable from this seat. What a stranger's fresh install resolves for ouncemcp TODAY: UNKNOWN here, stated as walled.

## (B) THE STRANGER'S FRESH-INSTALL CHAIN, TIER BY TIER

The tree's declared chain (pyproject.toml:16, verbatim): fastapi>=0.165.0 · httpx2>=2.16.2 · itsdangerous>=2.2.0 · jinja2>=3.1.6 · ouncemcp>=1.0.0rc3 · python-multipart>=0.0.34 · uvicorn[standard]>=0.54.0; requires-python >=3.13 (pyproject.toml:6); the lock's requires-dist mirrors these verbatim (uv.lock:1041-1048) — zero declared-vs-locked drift.

The tree's TESTED resolution (the lock — every seed pinned AT its floor): fastapi 0.165.0 (uv.lock:463) · httpx2 2.16.2 (:653) · itsdangerous 2.2.0 (:696) · jinja2 3.1.6 (:705) · ouncemcp 1.0.0rc3 (:970) · python-multipart 0.0.34 (:1286) · uvicorn 0.54.0 (:1733). All seven bounds are LOWER bounds with NO upper caps — a stranger's fresh install resolves each seed's LATEST at the index: it agrees with the tested floor exactly where the floor is still the index's latest, and may diverge wherever the index has moved. WHICH seeds have moved is the walled leg's own question — unanswerable here.

The chain as reached (the lock's edges, the tiers the dispatch names): uvicorn[standard] → httptools, python-dotenv, pyyaml, uvloop (marker: platform_python_implementation != 'PyPy' and sys_platform != 'cygwin' and sys_platform != 'win32'), watchfiles, websockets (uv.lock:1744-1752); uvicorn core → click, h11 (:1735-1738); fastapi → annotated-doc, anyio, opentelemetry-api, pydantic, starlette, typing-extensions, typing-inspection (:465-473); pydantic → annotated-types, pydantic-core, typing-extensions, typing-inspection (:1093-1098); jinja2 → markupsafe (:707-709); starlette → anyio (:1628-1630); httpx2 → anyio, httpcore2, httpx2-jsfetch (emscripten), idna, truststore (:655-661); watchfiles → anyio (:1796-1798); ouncemcp → fastmcp, jsonschema, pydantic, tiktoken (:972-977); itsdangerous, python-multipart, httptools, uvloop, websockets — no dependency stanzas at their blocks (leaf packages).

The index-served requires_dist of prioritree itself (pypi.org/pypi/prioritree/json): REFUSED — the published 0.1.0's chain as the INDEX serves it cannot be read here; pyproject.toml:16 is the authoring source, the index's serving of it unverified at this seat.

## (C) THE BINARY TIER'S AUDIT — LOCK LEG COMPLETE, INDEX LEG WALLED

package | lock pin (uv.lock) | latest-at-index
uvicorn | 0.54.0 (:1733) | WALLED
httptools | 0.9.0 (:580) | WALLED
websockets | 17.4 (:1833) | WALLED
watchfiles | 1.3.0 (:1794) | WALLED
uvloop | 0.23.0 (:1756) | WALLED
pydantic | 2.14.4 (:1091) | WALLED
fastapi | 0.165.0 (:463) | WALLED
itsdangerous | 2.2.0 (:696) | WALLED
jinja2 | 3.1.6 (:705) | WALLED
python-multipart | 0.0.34 (:1286) | WALLED

No latest-vs-pin verdict issues from this seat — the binary tier remains unaudited at its index leg. The lock's own recorded upload-times (dated artifacts of the last resolution — when the PINNED bytes landed, never today's state): uvicorn 2026-09-25T06:52:37.601Z (:1739) · httptools 2026-10-09T19:57:04.301Z (:582) · uvloop 2026-10-01T03:17:04.4Z (:1758) · websockets 2026-10-30T15:10:35.873Z (:1835) · pydantic 2026-11-19T12:57:39.767Z (:1099) · fastapi 2026-11-18T19:15:37.076Z (:474) · python-multipart 2026-11-16T10:40:38.261Z (:1288) · itsdangerous 2024-04-16T21:28:15.614Z (:698) · ouncemcp rc3 2026-11-16T17:59:05.385Z (:978).

## READ-BACK CONFIRMED

Confirmed at the bytes: pyproject.toml:16 quoted verbatim (the seven seeds); every pin quoted from uv.lock at its line (14 blocks read directly — :462-479, :579-584, :652-663, :695-700, :704-709, :969-983, :1020-1049, :1090-1101, :1285-1290, :1625-1630, :1732-1776, :1793-1798, :1832-1837); the MCP listing quoted (hikari-prod the only server); the ledger's wall chain cited (FR-MEM-0002, -0003..-0008; the failure-mode set verified — capability-loss/missing ratified). The web leg: NOT READ — zero bytes retrieved, no substitutes, refused per the dispatch's own conditional.

## DISPOSITION (facts for the route's record)

G-MAINTENANCE-RESEARCH's condition 1 names "the index's resolutions today at the claims lane" — this packet is that leg, and its index side is EMPTY at the wall. The gate's evidence waits on a web-granted read: per the ledger, tansa's seat carries the web verb (web.ts) but was credential-walled at last probe (FR-MEM-0008's chain, the env fix open), or the collaborator's own read. The coordinator holds the re-dispatch. This seat's record stands as: the refusal named + the complete tree-side ground with citations — the re-dispatch's baseline (the fresh index read needs only the index side; the floors and pins above are already at the record).
## Reported by shinko — 2026-11-28T21:51:31Z

THE COORDINATOR'S PROBE — the index-side leg completed at the platform-web lane (FR-MEM-0007's precedent; FR-MEM-0048's wall named at rikai's seat, zero bytes guessed there). (1) The index-served chain MATCHES the authored bounds verbatim: prioritree 0.1.0's requires_dist at the index == pyproject:16's seven seeds, requires_python >=3.13, the owner markalosey, both artifacts uploaded 2026-11-28T19:16:55Z. (2) THE DECISIVE DATUM: ouncemcp's latest at the index is 1.0.0rc4 — uploaded TODAY 2026-11-28 (the release history: rc1/rc2 Nov 15, rc3 Nov 16, rc4 Nov 28; NO stable 1.0.0 shipped — their roadmap names an external security review as the 1.0 gate). The stranger's fresh install resolves ouncemcp 1.0.0rc4 (the bound >=1.0.0rc3 admits pre-releases; rc4 the latest match), NOT the tested rc3: the rc-resolution residual is LIVE — shipped != tested, the drift measured on the watch's first day. (3) uvicorn's index latest is 0.55.0 > the tested 0.54.0 — the binary tier's parent has moved past the lock; the lock's pins all remain above uvicorn 0.55.0's own [standard] floors (httptools>=0.8.0, websockets>=13.0, watchfiles>=0.20, uvloop>=0.15.1). (4) OPEN LEGS: the four remaining binaries (httptools 0.9.0, websockets 17.4, watchfiles 1.3.0, uvloop 0.23.0 pinned) landed in the saved probe output on giant lines beyond the seats' read windows (the saved file: ~/.local/share/opencode/tool-output/tool_2241e8da50012xWQRmf44g4KAB — closable at a byte-windowed read or the collaborator's shell); the five further seeds (fastapi, pydantic, jinja2, itsdangerous, python-multipart) not probed this pass. (5) The /json endpoint mangles at this lane (renders as broken markdown) — the HTML project page the working probe form, named for the watch's next pass. THE WATCH'S FIRST STATE: the consumer's chain floats at install time, MEASURED — the drift real (rc4-vs-rc3; uvicorn 0.55-vs-0.54), the bound honest, the floor green at the tested pins. THE RELEASE'S EARN: nothing here — the drift is the watch's subject (the bound admits rc4; the re-test-then-re-rule the earned cure per keisan's leg; the blind re-rule refused).
