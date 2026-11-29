<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/gaps-diagnosis

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T00:30:49Z |
| 2 | report | shindan | 2026-11-29T00:40:57Z |
## Reported by shindan — 2026-11-29T00:40:57Z

# THE GAPS DIAGNOSIS — shindan (診断), packet research/gaps-diagnosis, route prioritree-error-teaching, 2026-11-28

The honest condition of the four gaps, each named exactly at the bytes. Every cite below re-read at the file's current bytes this sitting; every grep run this sitting at the live tree.

## (1) GAP 1 — the 500 crash envelope: LANDED (the service face whole; the web child carries its own fold — not service-only)

**The service's crash envelope, verbatim (src/prioritree/service.py:368-393):**
```
368: @app.exception_handler(Exception)
369: def fold(request: Request, exc: Exception) -> JSONResponse:
370:     """Fold the unexpected exception into the same three-part envelope — the 500 crash envelope.
...
389:     _attempted = f"{request.method} {request.url.path}"
390:     return JSONResponse(
391:         status_code=500,
392:         content={EXPECTED: _attempted, FOUND: f"{type(exc).__name__}: {exc}", NEXT_ACTION: ESCALATION},
393:     )
```
The docstring names its own provenance: "Q-error-teaching's gap 1 — CRASHES ARE FIRST-CLASS CITIZENS: the app-level catch-all (ONE emission point, the whole ASGI surface covered including framework-raised errors) folds any uncaught exception into the same three-part form — expected the request attempted (the method + the path), found the exception's type + message verbatim, next_action the escalation constant. Starlette's ServerErrorMiddleware sends the envelope then RE-RAISES: the traceback rides uvicorn's LOGGING channel, never the body."

**The three-part render at the error paths (the service's one render point + the handler set):**
- `render_refusal` (service.py:291-314) — THE one render point, the six-family union (StoreRefusedError | VotesRefusedError | TallyRefusedError | KeyVerifyError | KeyScopeError | SupersedeRefusedError) → `{EXPECTED: refusal.expected, FOUND: refusal.found, NEXT_ACTION: refusal.next_action}` (:314).
- `rebadge` (:317-365) — RequestValidationError → the 400 family grammar constructed from schema + violation (found the violation as carried, ';'-joined).
- `fold` (:368-393) — the 500 crash envelope, quoted above.
- `refuse` (:403-439) — StarletteHTTPException → the family grammar at 404/405 (the route table as the cure vocabulary).
- `refuse_key` (:442-449) — KeyVerifyError → 401, render_refusal.
- `refuse_scope` (:452-459) — KeyScopeError → 403, render_refusal.
- The routes' catch tables → render_refusal at :501/:503 (register), :539/:541 (next), :601/:603/:605 (vote — the :605 the SupersedeRefusedError 403), :630/:632 (census), :669/:671/:673 (tally), :711 (manifest).

**The tier answer — NOT service-only, and NOT uniform-every-tier: the envelope's law is held at BOTH HTTP faces, each its own instance; the CLI and MCP carry their own ruled forms:**
- The WEB CHILD carries its own fold (src/prioritree/web.py:559-590, `@web_app.exception_handler(Exception)` + `def fold`) — the child is a SEPARATE application (its docstring: "the parent's fold never re-sends once the child's response started"); FRAGMENT lane (/ui/*) → the fold fragment at 200 (the sitting context preserved); PAGE lane → fold.html at the honest 500 (:583-590). Its provenance cites Q-error-teaching (:575). The child's own three-part renderers: `_fields` (:451-467, the one read point), `_refuse_fragment` (:503-523, refuse.html at 200), `_auth_page` (:488-500, 401/403), `_unknown` (:470-485, 404), the child's `refuse` (:526-556, the 404/405 JSON — "the IDENTICAL family grammar as the parent's shadowed handler"), `refuse_csrf` (:593-612).
- The CLI's unexpected channel is the traceback BY RULING (cli.py:533-535; the docstring :495-499: "the unexpected is unanticipated by definition — the traceback is the only honest rendering") — exit 2, never a three-part 500 (the CLI has no wire).
- The MCP has NO own crash catch-all — the typed catches map to error values (mcp_server.py:610-615); anything uncaught rides the OunceMCP substrate's own channel.

**STATE: LANDED — the service face whole at the current bytes; the same law re-carried at the web child (its own fold, the fragment/page split); the CLI's and MCP's channels their own ruled forms, named honestly.**

## (2) GAP 2 — the durable refusal record: ABSENT

**The runtime home's current contents (.prioritree/, read this sitting — 6 entries):** `.prioritree.lock`, `keys.jsonl`, `mcp-server.log`, `runs/`, `server.log`, `server.pid` — **no refusal record anywhere** (no refusals log, no refusals directory, no refusal artifact of any form; runs/ holds only RUN-0001..0011.jsonl).

**The refusal-logging grep (the honest answer):** grep for `import logging|logging\.|logger` across src finds exactly THREE log calls — and ALL are boot markers, none at any refusal site:
- service.py:233 — `logging.getLogger(_BOOT_LOG_CHANNEL).info(` (the auth/keys boot line)
- web.py:397 — `logging.getLogger("uvicorn.error").info(` (the web tier key boot line)
- mcp_auth.py:123 — `logging.getLogger(_BOOT_LOG_CHANNEL).info(` (the MCP boot line)

**ZERO log calls exist at any refusal site.** The only refusal-adjacent channel is implicit and crash-only: the fold's traceback rides uvicorn's own logging by Starlette's RE-RAISE (service.py:377-378) — a side-effect of the crash envelope's design, never a prioritree log call, and it carries only UNCAUGHT crashes — the typed refusals are caught and rendered, never logged. A refusal crosses the wire and vanishes from the record.

**What the record would carry (named for the design, per the ask's own fields):** the CLASS (which of the nine typed families refused), the THREE PARTS (expected/found/next_action — the fields every family carries as data), the SURFACE (which tier/route/tool refused — the CLI's argv, the service's method+path, the web's lane, the MCP's tool), and the TIMESTAMP. Nothing at the bytes today carries any of these durably.

**STATE: ABSENT — confirmed at the runtime home's bytes and at the zero-log-call grep.**

## (3) GAP 3 — the keyword-only constructor idiom: ABSENT at the signature (all nine positional); the audit guarantee's reach: existence-only

**Every RefusedError-family constructor's current signature — ALL POSITIONAL (no `*` keyword-only marker at any of the nine):**
1. registry.py:103 — `def __init__(self, expected: str, found: str, next_action: str) -> None` (RegistryRefusedError, class at :89)
2. votes.py:160 — same (VotesRefusedError, class at :144)
3. votes.py:191 — same (SupersedeRefusedError, class at :175)
4. run_store.py:94 — same (StoreRefusedError, class at :77)
5. key_store.py:81 — same (KeyStoreRefusedError, class at :65)
6. tally.py:138 — same (TallyRefusedError, class at :122)
7. key_verify.py:60 — same (KeyVerifyError, class at :41)
8. key_verify.py:98 — same (KeyScopeError, class at :78)
9. web.py:224 — same (CsrfRefusedError, class at :207)

**The audit guarantee's current reach (the grep run this sitting):** grep for `(RefusedError|VerifyError|ScopeError)\(` across src returns **90 matches = the 9 class definitions + 81 construction sites** — and the honest answer to "do you find them ALL?": **YES — every construction site carries its class name at the call** (80 `raise X(` sites + one `return KeyVerifyError(` helper construction at key_verify.py:132, the _refuse_unknown_key mint). No aliasing, no dynamic construction, no hidden mint — the grep is complete over construction. The per-family site counts: KeyStoreRefusedError 19 raises (key_store.py), StoreRefusedError 31 (run_store.py), VotesRefusedError 13 + SupersedeRefusedError 1 at votes.py:645 + 2 at session.py (198, 230) + 1 the wrap's re-construction at votes.py:469, RegistryRefusedError 11 (registry.py), CsrfRefusedError 1 (web.py:288), KeyVerifyError 2 (key_verify.py:132 return + :203 raise), KeyScopeError 1 (key_verify.py:203), TallyRefusedError 1 (tally.py:531).

**The reach's limit, named exactly:** the grep proves every site EXISTS and names its class — it cannot prove the three strings land in the right FIELDS. The positional signatures mean a swapped-argument call (expected/found transposed) would pass every grep audit green; the keyword discipline lives at the call sites' convention (observed at the sites read this sitting — e.g., votes.py:218 `expected=(...)`, registry.py:128-129, the wrap's votes.py:469-472 — but a convention across 81 sites, never the signature's law). The wrap itself (votes.py:466-473) shows the re-construction pattern: `except RegistryRefusedError as refusal: raise VotesRefusedError(expected=refusal.expected, found=refusal.found, next_action=refusal.next_action) from refusal` — grep-visible, keyword-formed by convention only.

**STATE: ABSENT (the idiom) — all nine signatures positional at the current bytes; the audit's reach today is existence-only, the argument semantics unenforced.**

## (4) GAP 4 — the aggregate form: ABSENT; the rendering surfaces: FOUR

**The aggregate's absence (grep run this sitting):** grep for `first.repair|refusal_count|repair.first|refusals` across src returns 45 matches — **ALL prose** (docstrings and comments naming "refusals" as a concept, e.g., "the door's refusals ride through BY TYPE"); ZERO code counting refusals, ZERO first-repair form, ZERO aggregate record. The runtime home holds no refusal artifact (see gap 2). **No refusal-count/first-repair form exists anywhere at the bytes. STATE: ABSENT.**

**The rendering surfaces, counted — FOUR, each carrying the same three-part grammar in its own medium, each render site cited:**
1. **The CLI's stderr** — cli.py:530-532: `except (StoreRefusedError, VotesRefusedError, TallyRefusedError, KeyStoreRefusedError) as refusal: _report_error(str(refusal)) → return EXIT_REFUSED` — the str(e) PASS-THROUGH (the grammar rendered by the constructor at super().__init__; _report_error at cli.py:127-139: "the refusal channel's single render point — the three typed refusals' str(e) PASS-THROUGH bytes (the grammar already rendered; a re-render from fields yields identical bytes)" — `print(line, file=sys.stderr)` at :139). Medium: stderr text, exit 1.
2. **The service's JSON body** — service.py:291-314 render_refusal (the one render point, :314 the three-key return) → the handlers (:449 the 401, :459 the 403) and the six routes' catch tables (:501/:503, :539/:541, :601/:603/:605, :630/:632, :669/:671/:673, :711); plus the constructed grammars at rebadge (:362-365, the 400), refuse (:436-439, the routing), fold (:390-393, the 500). Medium: the wire's JSON body, status-dispatched.
3. **The web's rendered page/fragment** — web.py's child renderers: `_fields` (:451-467, the one read point over the body's three keys), `_refuse_fragment` (:503-523, refuse.html at 200 — "the refusal is SEEN, never a silent OK"), `_auth_page` (:488-500, auth.html at 401/403), `_unknown` (:470-485, unknown.html at 404), the child's `refuse` (:526-556, the 404/405 JSON over the mounted whole's union lanes), the child's `fold` (:559-590, the fragment-at-200/page-500 split), `refuse_csrf` (:593-612, the dedicated CSRF fragment). Medium: rendered HTML (page + fragment lanes).
4. **The MCP's refusal mapping** — mcp_server.py: `_render_refusal` (:274, the refusal read as data), `_render_three_part` (:277-290 — the labeled '|'-joined message, "the structured payload of the error value"), `_refuse` (:293-312 — the family's class mapped: StoreRefusedError → NotFound (the 404 lineage), VotesRefusedError → InvalidInput (the 422 lineage)), and the cast catch's SupersedeRefusedError → `PermissionDenied(_render_three_part(...))` (:610-615). Medium: the OunceMCP error VALUE carrying the structured ThreePart.

**THE COUNT: FOUR surfaces — the CLI's stderr, the service's JSON body, the web's rendered HTML, the MCP's error value.** (The ask's "three or four?" — four: the web is a true renderer, not a pass-through of the service's JSON; its pages and fragments render the three fields as HTML through their own one-read-point `_fields`.)

## (5) THE FIFTH-REFUSAL SEAM — the bytes quoted verbatim; the audit guarantee's hole named exactly

**cli.py:527-535 (the seam whole, the composition's :530 pin re-derived at the current bytes — :530 IS the four-tuple catch line):**
```
527:     except ExhaustedQueue as done:
528:         _report(str(done))
529:         return EXIT_OK
530:     except (StoreRefusedError, VotesRefusedError, TallyRefusedError, KeyStoreRefusedError) as refusal:
531:         _report_error(str(refusal))
532:         return EXIT_REFUSED
533:     except Exception:
534:         traceback.print_exc()
535:         return EXIT_UNEXPECTED
```

**votes.py:175-189 + :191-205 (the class definition's lines — the composition's :205 pin re-derived: :205 IS the parentage call, the super().__init__ render):**
```
175: class SupersedeRefusedError(Exception):
176:     """SupersedeRefusedError — the author-refusal: expected, found, next_action.
...
183:     Refuses when: never — it IS the refusal; the message renders all three
184:     fields so an uncaught traceback still names the legal form.
...
191:     def __init__(self, expected: str, found: str, next_action: str) -> None:
...
202:         self.expected = expected
203:         self.found = found
204:         self.next_action = next_action
205:         super().__init__(f"refused — expected: {expected} | found: {found} | next: {next_action}")
```
The parentage: `class SupersedeRefusedError(Exception)` (:175) — the same family form as VotesRefusedError (:144). The sole raise site: votes.py:645 (the supersedes author check — the stage-5 door).

**The CLI's own docstring names the seam honestly (cli.py:11-17):**
```
11: 0/1/2 — 0 success AND DONE (ExhaustedQueue caught BY TYPE, its full three-field
12: message on stdout), 1 the refusal lineage (the four typed refusals, str(e)
13: verbatim on stderr), 2 the argv+unexpected channel (argparse's SystemExit
14: propagates untouched; the traceback rides verbatim). The door's FIFTH typed
15: refusal — SupersedeRefusedError, the supersedes author mismatch — rides this
16: tier's exit-2 unexpected lane (the service maps it 403, the mcp door
17: PermissionDenied; the channel named honestly, never hidden).
```

**THE AUDIT GUARANTEE'S OWN HOLE, NAMED EXACTLY:** the guarantee — "grep for refuse( and you have audited the entire failure vocabulary" — holds at the SERVICE (:605, SupersedeRefusedError → the 403 via render_refusal) and the MCP (:612-615, → PermissionDenied via _render_three_part), but is FALSE at the CLI: the catch tuple at :530 names FOUR of the five door-reachable families; the FIFTH (SupersedeRefusedError, raised at votes.py:645 — reachable through `prioritree vote --supersedes`) rides the `except Exception` fall-through at :533-535 — the crash channel: traceback on stderr, exit 2, in place of the ruled refusal channel (str(e) grammar, exit 1). A grep for `Supersede` in cli.py finds EXACTLY ONE match — the docstring mention at :15 — never a catch. The hole's exact shape: the exit-code map documents "the four typed refusals" (:12) while the door raises five; the fifth's three-part grammar still reaches the stranger only because the class's own message renders the fields (votes.py:205, the "uncaught traceback still names the legal form" mitigation at :183-184) — the mitigation lives in the message, never in the channel. The channel is named honestly in the tree's own bytes (:14-17, "never hidden") — the lean is DOCUMENTED, not silent; the audit's completeness claim is what it breaks.

## THE STATES, SUMMARIZED

| Gap | State | The evidence |
|---|---|---|
| 1 — the 500 crash envelope | **LANDED** | service.py:368-393 (fold, the ruled envelope) + :291-314 (the one render point) + the five handlers + the routes' sites; web.py:559-590 (the child's own fold, Q-error-teaching cited at :575); CLI/MCP their own ruled channels |
| 2 — the durable refusal record | **ABSENT** | .prioritree/'s 6 entries (no refusal artifact); zero log calls at refusal sites (the 3 logging matches are all boot markers: service.py:233, web.py:397, mcp_auth.py:123); the crash traceback rides uvicorn's channel by re-raise only |
| 3 — the keyword-only constructor idiom | **ABSENT** (all nine positional) | registry.py:103, votes.py:160, votes.py:191, run_store.py:94, key_store.py:81, tally.py:138, key_verify.py:60, key_verify.py:98, web.py:224 — the grep finds ALL 81 construction sites (existence-complete), the argument semantics unenforced |
| 4 — the aggregate + the fourth surface | **ABSENT** (aggregate) / **FOUR surfaces** (count) | zero refusal-count/first-repair code (45 prose matches only); the four render sites: cli.py:530-532, service.py:291-314+, web.py:451-612, mcp_server.py:274-312 + :610-615 |

## THE READ-BACK CONFIRMED

Every quote above was read at the file's current bytes this sitting and re-verified against the read output before quoting: the two seams re-derived at their carried pins (cli.py:530 confirmed as the four-tuple catch line; votes.py:205 confirmed as the super().__init__ parentage call); all nine constructors read at their class definitions (not assumed from one); the construction grep run live (90 matches counted from the output, the 9 definitions separated from the 81 sites by reading each match's line); the logging grep run live (3 matches, each read at its context — all boot markers); the aggregate grep run live (45 matches inspected — all prose); the .prioritree/ listing read at the sitting's own moment (6 entries). The honest limits named: the call sites' keyword form was observed at the sites read, not audited across all 81 (the signatures' positional law is the verified claim); the web's renderer set cited at the handlers and helpers read whole (:445-619).

The diagnosis ends here; the design is another seat's.
