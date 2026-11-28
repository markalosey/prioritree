<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/divergence-state

**Route:** prioritree-maintenance (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T21:17:35Z |
| 2 | report | shindan | 2026-11-28T21:42:46Z |
## Reported by shindan — 2026-11-28T21:42:46Z

# THE STATE DIAGNOSIS — shindan (診断), packet research/divergence-state, route prioritree-maintenance, 2026-11-28

The standing hypothesis carried whole, never assumed: **the connected server's build versus the tree's bytes** — the acknowledged-divergence's cause (a dedup-proven re-send reading acknowledged:false at the live tools lane, thrice-observed at RUN-0009/0010/0011). One primary act: the connected server's build identified at its own surface. Every quote below re-read at the file's own bytes this sitting; every date derived from the files' own recorded_at/created_at bytes, never assumed.

## (a) THE TREE'S THREADING RE-PINNED AT THE SEAMS — the current bytes, verbatim

All four carried pins re-derive at the named lines — the acknowledged flag threads True at every layer, the bytes whole at the current generation.

**SEAM 1 — the ledger's dedup hit (src/prioritree/votes.py:663-667):**
```
663:         original_id = self._dedup.get(dedup_key)
664:         if original_id is not None:
665:             # The LOUD ack — the original handle, the original record, the
666:             # UNCHANGED count, acknowledged=True (never a silent dup).
667:             return original_id, self._votes[original_id], len(self._votes), True
```

**SEAM 2 — the persistence door's pass-through (src/prioritree/run_store.py:861-872):**
```
861:         vote_id, record, count, acknowledged = self._session.cast_vote(
862:             self._handle,
863:             pair,
864:             winner,
865:             comparator_id,
866:             comparator_class,
867:             notes,
868:             supersedes,
869:             presentation_order,
870:         )
871:         if acknowledged:
872:             return vote_id, record, count, acknowledged
```

**SEAM 3 — the locked delegation, the tuple verbatim (src/prioritree/service_store.py:184-193):**
```
184:         with Lock(self._store_home), self._lock:
185:             return Persist.load(self._store_home, run_id).cast(
186:                 pair,
187:                 winner,
188:                 comparator_id,
189:                 comparator_class,
190:                 notes,
191:                 supersedes,
192:                 presentation_order,
193:             )
```

**SEAM 4 — the tool face's CastAck (src/prioritree/mcp_server.py:600-616):**
```
600:         vote_id, _record, count, acknowledged = _seam.cast(
601:             body.run_id,
602:             body.pair,
603:             body.winner,
604:             comparator_id,
605:             comparator_class,
606:             body.notes,
607:             body.supersedes,
608:             body.presentation_order,
609:         )
610:     except (StoreRefusedError, VotesRefusedError) as refusal:
611:         raise _refuse(refusal) from refusal
612:     except SupersedeRefusedError as refusal:
613:         raise PermissionDenied(
614:             _render_three_part(refusal.expected, refusal.found, refusal.next_action),
615:         ) from refusal
616:     return CastAck(vote_id=vote_id, count=count, acknowledged=acknowledged)
```

**THE WEB ROUTE'S PINNING TEST (tests/test_web_face.py:1105-1119, test_acknowledged_flag_true_through_the_web_route):**
```
1105: def test_acknowledged_flag_true_through_the_web_route(client: TestClient, tmp_path: Path) -> None:
1106:     """The byte-identical re-send through the route echoes — the undo citing the ORIGINAL, the census unchanged."""
1107:     identified = _identified(client)
1108:     assert "already recorded with the same answer" not in identified.text  # the fresh cast — no echo
1109:     assert f'hx-get="/ui/runs/{_RUN_ID}/pair?item_a=a&amp;item_b=b&amp;supersedes=VOTE-0001"' in identified.text
1110:     again_token = _scrape_csrf(client.get(f"/ui/runs/{_RUN_ID}/pair").text)
1111:     again = client.post(
1112:         f"/ui/runs/{_RUN_ID}/vote",
1113:         data={**_FORM_VOTE, "comparator_id": "mark", "csrf_token": again_token},
1114:     )
1115:     assert again.status_code == 200
1116:     # RUN-0009's live divergence the named residual — never leaned on, never diagnosed here
1117:     assert "already recorded with the same answer" in again.text  # the flag's truth through the route's read
1118:     assert f'hx-get="/ui/runs/{_RUN_ID}/pair?item_a=a&amp;item_b=b&amp;supersedes=VOTE-0001"' in again.text
1119:     assert len(Serialize(tmp_path).census(_RUN_ID).vote_log) == 1  # the write never landed twice
```

The tree's CURRENT bytes: the dedup hit returns the original handle + the unchanged count + acknowledged=True (seam 1); the door passes the flag and returns early on True (seam 2); the locked seam carries the tuple verbatim (seam 3); the tool face returns CastAck(acknowledged=acknowledged) (seam 4); the web route's re-send echoes and the census stays at one (the pinning test) — the test itself naming RUN-0009's live divergence as the residual, never leaned on. THE TREE'S BYTES ARE WHOLE.

## (b) THE RUNNING BUILDS AT THE MARKERS

### b1. The web tier — pid 51090, LIVE NOW, a pre-land build

The pid file (.prioritree/server.pid) reads `51090`. The lifecycle status this sitting: `pid: 51090 (live)`, `port: 8000 answering-and-armed (HTTP 401 on /runs/RUN-9999/next; AUTH=on, the ready form)`. My status probe appended server.log:45 — the log IS the live process's own; its boot lines are the running process's.

The boot lines (.prioritree/server.log:1-6, verbatim — uvicorn's lines here carry NO timestamps):
```
1: INFO:     auth: on | keys: /Users/marklosey/projects/prioritree/.prioritree/keys.jsonl | count: 4
2: INFO:     web tier key: present (a six-token grant)
3: INFO:     Started server process [51090]
4: INFO:     Waiting for application startup.
5: INFO:     Application startup complete.
6: INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

The start time — BOUNDED by two instruments, not exact (the pidfile carries only the number; the boot lines carry no timestamps):
- LOWER BOUND: the boot line says `count: 4`; keys.jsonl holds exactly 4 keys, all created_at 2026-11-26T03:39:01.915638Z → 03:39:02.097270Z (mark human six-scope, jikko/kensho/moho llm) — the boot is AFTER 2026-11-26T03:39:02Z.
- UPPER BOUND: the log's RUN-0008 session — 16 swap-chain pair-GETs + 16 vote-POSTs (server.log:8-40) — maps 1:1 onto RUN-0008.jsonl:305-320 (VOTE-0304 → VOTE-0319, recorded_at 2026-11-26T22:15:55.760349Z → 2026-11-26T22:16:42.494587Z, comparator "Mark Losey"; every GET's pair verified against its record, all 16) — the boot precedes all log traffic, so BEFORE 2026-11-26T22:15:55Z.

**Boot window: 2026-11-26T03:39:02Z < boot < 2026-11-26T22:15:55Z — the day BEFORE every land.** The lands: the journey 2026-11-27, the polish 2026-11-27, the publish close 2026-11-28 19:50Z. pid 51090's boot precedes ALL THREE.

No restart marker exists: `make start` truncates the log (Makefile:34, `> .prioritree/server.log`) — any restart would have wiped the boot and re-logged; the log holds ONE boot (51090's) and no later boot lines. The process is live now, ≥2 days old, still holding the 2026-11-26 generation in memory. The install shape settles the mechanism: .venv/lib/python3.13/site-packages holds `_editable_impl_prioritree.pth` — an EDITABLE install; the process's in-memory code = the tree's bytes AT ITS BOOT. (The publish effort's "stale baked body" finding — moho's cold-install walk, reports/research/cold-install-walk.md:67 — was the dist-info METADATA's README bake, the 480/1256 generation against the tree's 490/1341 — the artifact's served story, NOT the code: the code rides live-src.)

**VERDICT for the pid file's running process: built from bytes BEFORE all three lands — a stale build, affirmatively, at the markers' own showing.**

### b2. The MCP tier — the tools lane's managed form: the last boot pre-land and DEAD

.prioritree/mcp-server.log, the whole file is ONE session (Makefile:85's `>` truncates at every mcp-start), verbatim at the load-bearing lines:
```
1: [ouncemcp] prioritree: 1,695 startup tokens across 5 tools (o200k_base)
2: [ouncemcp] discovery: direct (direct costs 1,695 tokens, within the 4,000-token threshold)
26: [11/23/26 14:23:36] INFO     Starting MCP server 'prioritree'   transport.py:358
27:                              with transport 'http' on
28:                              http://127.0.0.1:8100/mcp
29: INFO:     Started server process [25047]
30: INFO:     Waiting for application startup.
31: INFO:     Application startup complete.
32: INFO:     Uvicorn running on http://127.0.0.1:8100 (Press CTRL+C to quit)
33-35: INFO:     127.0.0.1:56281/56285/56292 - "GET /mcp HTTP/1.1" 400 Bad Request   (the discovery probes)
36: INFO:     Shutting down
37: INFO:     Waiting for application shutdown.
38: INFO:     Application shutdown complete.
39: INFO:     Finished server process [25047]
```
The log ENDS at that finish: the 11/23 instance is dead per its own log; `.prioritree/mcp-server.pid` is ABSENT (the Makefile's mcp-stop removes it; a later mcp-start would truncate + re-banner — none did). The 11/23 boot predates all three lands by 4-5 days — and its log shows NO POST traffic at all: no tool call ever went through it.

The three observations, dated by the run files' own bytes: RUN-0009.jsonl (manifest registered_at 2026-11-27T19:40:49.807305Z; VOTE-0001 19:41:02.173462Z, VOTE-0002 19:41:08.188345Z), RUN-0010.jsonl (registered 2026-11-27T23:32:44.977212Z; votes 23:33:10.494765Z → 23:34:23.153874Z), RUN-0011.jsonl (registered 2026-11-28T16:09:31.607632Z; votes 16:09:41.724625Z → 16:10:18.865854Z) — all AFTER the 11/23 boot, served by a process whose boot marker is NOT in this log.

**The connected tools server is NOT the logged instance.** Its boot marker is absent from this tree (the harness's spawn form — the stdio member path — keeps no log/pid here). The connected surface's own offering, read this sitting: the three served tool descriptions (runs.next, votes.census, runs.tally) are byte-identical to the tree's current docstrings (mcp_server.py:538-549, :621-623, :633-642) — the match confirms toolset identity but cannot date the build: the texts predate the lands (the 11/23 log's own "5 tools" count already matched the current five).

### b3. No post-land boot marker exists anywhere on the tree

The web tier: one boot, 2026-11-26. The MCP tier: one boot, 2026-11-23, dead. Nothing on this tree evidences ANY process started after the journey (2026-11-27). The stdio spawn form is marker-less BY DESIGN — so the tree's silence cannot date the connected tools server either way: absence of a marker is not evidence of absence of a post-land spawn, and it is not evidence of one.

## (c) THE HYPOTHESIS'S STATE AT THIS LEG'S EVIDENCE

**UNSETTLED — consistent with every marker read, leaning supported; the decisive marker is absent from this tree.** The reason, in full:

1. **The tree's bytes: CONFIRMED whole** — the acknowledged flag threads True at every layer (the four seams verbatim) + the web route's pinning test. The premise side of the hypothesis holds at the current bytes.
2. **The tree's one live, pid-pinned server (the web tier, 51090) is AFFIRMATIVELY a pre-land build** — boot pinned to 2026-11-26, before the journey (11-27), the polish (11-27), the publish close (11-28 19:50Z) — live right now, no restart after any land. At the WEB lane the build-vs-bytes divergence is demonstrated by the markers themselves: the live web tier holds the 11-26 generation while the tree's current bytes (the pinning test's own object) are post-land.
3. **The connected TOOLS server — the lane where the three observations read acknowledged:false — carries NO boot marker on this tree.** Its build age is the hypothesis's decisive fact, and this tree's markers cannot show it: the managed MCP instance (11-23) is dead per its own log and served no tool traffic; the connector's spawn form keeps no marker here. The settling evidence lives off-tree (the harness's spawn record) or in the decisive live test — the parallel repro leg's restart + dedup-proven re-send, the before/after at the rebound server.
4. **Nothing this leg read contradicts the hypothesis** — no post-land boot marker exists anywhere on the tree; every datable process is pre-land (the web tier 11-26, the MCP instance 11-23). **Nothing confirms the connector itself is pre-land either.** Hence: unsettled at the connector's own surface — the hypothesis carried whole, never assumed, never leaned on.

## THE READ-BACK CONFIRMED

Every seam's bytes quoted above was read at the file's current bytes this sitting and re-verified against the read output before quoting (the seams read at their exact carried ranges; all four re-derived cleanly — no pin drift). The logs were read twice — the second read showing my own status probe appended as server.log:45 (port 54568), confirming the log-process identity (the boot lines at the top belong to the live pid 51090). The dating is derived only from the files' own bytes: keys.jsonl's created_at, the run files' recorded_at, RUN-0008's 16/16 session match — never assumed, never the calendar's. The honest gaps named: (i) the pidfile carries no timestamp — the boot is bounded, not exact; (ii) the web boot lines carry no timestamps — uvicorn's format here; (iii) the connected tools server's boot marker is absent from this tree — named as the missing evidence, never guessed around.

The diagnosis ends here; the fix is another seat's.
