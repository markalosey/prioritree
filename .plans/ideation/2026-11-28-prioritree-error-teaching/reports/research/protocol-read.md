<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/protocol-read

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T00:30:49Z |
| 2 | report | rikai | 2026-11-29T00:40:57Z |
## Reported by rikai — 2026-11-29T00:40:57Z

THE PROTOCOL READ — rikai (理解), packet research/protocol-read (route prioritree-error-teaching, 2026-11-29)

## (1) THE RECORD'S SPEC — THE SERVICE STORE'S Q-ERROR-TEACHING, VERBATIM WHOLE

Read at the tool's own channel (`junro query question --id Q-error-teaching`, store .plans/ideation/2026-11-21-prioritree-service; status open, rulings []) — the backlog's own words:

"BACKLOG (the collaborator's directive, 2026-11-21): implement the three-part refusal's FULL PROTOCOL per \"Errors Should Teach\" (linkedin.com/pulse/errors-should-teach-mark-losey-nh3pc — the collaborator's own article; the reference implementations live in kepric/tane, cited at the build). THE AUDIT, on the tree's own bytes — IMPLEMENTED (the pattern's core shape, the family grammar): every refusal type carries (expected, found, next_action) with the rendered \"refused — expected: … | found: … | next: …\" form (RegistryRefusedError/VotesRefusedError/TallyRefusedError/StoreRefusedError); the catalog principle live (the legal sets named in every refusal — the comparator classes, the declared verdicts, the live set in the missing-file refusal); the honest exit (the CLI's 0/1/2, DONE never an error, never 0-on-refused); deterministic, tested refusals (the corruption suites assert on all three fields); the \"Refuses when\" doc contract (the five-field docstrings' second field). THE GAPS (the full protocol NOT yet implemented): (1) THE CRASH ENVELOPE — \"crashes are first-class citizens\": the unexpected exception folded into the same envelope; the CLI's exit-2 channel renders the raw traceback, not the normalized shape (THE NEXT BOUNDARY: the service face's 500 mapping — the upcoming G-SERVICE-FACE brief rules the body; Q-service-routes ruled \"500 the unexpected\" without pinning the body's shape); (2) THE DURABLE REFUSAL RECORD — \"recorded, always\": timing, provenance, the payload, the shape landing as durable data (the tree has no runtime refusal record — the friction ledger is process friction, not runtime); (3) THE SINGLE KEYWORD-ONLY CONSTRUCTION IDIOM — the refusal constructors are positional, not keyword-only (the field-transposition guard; \"grep for refuse( and you have audited the entire failure vocabulary\"); (4) THE AGGREGATE REFUSAL'S FORM — the named count + the first repair on composed refusals (\"refuse whole, land nothing\" holds by construction; the count+first-repair form does not); (5) THE FOURTH RENDERING SURFACE — the log/record channel (console: implemented; docs: implemented; wire: by ruling in the service face; the durable record: absent, riding gap 2). THE IMPLEMENTATION EARNS AT the collaborator's ruling: the boundary items (the crash envelope, the guard's totality) natural at the service-face unit; the record, the idiom, and the aggregate form at a future widening effort; the reference implementations tane/kepric the cited ground."

THE SPEC'S PARTS ENUMERATED: IMPLEMENTED — (i) the three-part form on every refusal type; (ii) the catalog principle; (iii) the honest exit (0/1/2); (iv) deterministic, tested refusals; (v) the "Refuses when" doc contract. GAPS — (1) the crash envelope; (2) the durable refusal record; (3) the keyword-only construction idiom; (4) the aggregate refusal's form; (5) the fourth rendering surface (the log/record channel).

PROTOCOL-RELEVANT RULINGS AT THE SERVICE STORE (cited): Q-service-routes' ruled resolution — "500 the unexpected" ruled WITHOUT pinning the body's shape (junro.json:329 the add-ruling amendment, :528 the resolution field; :195 the G-SERVICE-FACE gate condition carrying the same mapping, :377 the add-gate amendment); Q-error-teaching's own mint (junro.json:441 the add-question amendment; :583-584 the open_questions entry) with rulings [] — never ruled at that store, the half-ruled spec by its own design. The store's packets carry gap 1's landing record: packets.jsonl:26 (build/service-face dispatch — "THE 500 CRASH ENVELOPE (Q-error-teaching's gap 1 landed...)"), :27 (kensho's re-run confirming the envelope's three fields), :45 (the close — "Q-error-teaching OPEN and banked (gap 1 landed at the service face; the rest at a future widening effort)").

## (2) THE MECHANISM AT THE CURRENT BYTES — THE CHAIN TRACED

THE FAMILY (nine three-part classes + the DONE signal — WIDER than the spec's four):
- RegistryRefusedError — registry.py:89; __init__ :103 POSITIONAL; fields :112-114; message :115
- VotesRefusedError — votes.py:144; :160; :169-171; :172
- SupersedeRefusedError — votes.py:175 (parent Exception, NOT VotesRefusedError); :191; :202-204; :205
- TallyRefusedError — tally.py:122; :138; :147-149; :150
- StoreRefusedError — run_store.py:77; :94; :104-106; :107-108 (_prefix "refused")
- KeyStoreRefusedError — key_store.py:65; :81; :91-93; :94-95
- KeyVerifyError (the 401's typed data) — key_verify.py:41; :60; :71-73; :74-75
- KeyScopeError (the 403's typed data) — key_verify.py:78; :98; :109-111; :112-113
- CsrfRefusedError — web.py:207; :224; :226-228; :229
- ExhaustedQueue — session.py:60 (the DONE signal, "exhausted —" prefix :101, NEVER a refusal); :87; :98-100
- policy.py: NO refusal class, by its own law (policy.py:58 "the denial is DATA, never a raised grammar"; :80 "TallyRefusedError there, never a second grammar here")
EVERY constructor POSITIONAL: `def __init__(self, expected: str, found: str, next_action: str) -> None` at all nine sites — gap 3's current form confirmed.

THE RENDER HELPERS (the one-render-point law per tier):
- CLI: _report cli.py:112-124 (stdout); _report_error :127-139 (:139 print to stderr — the str(e) PASS-THROUGH, the grammar already rendered at __init__)
- Service: render_refusal service.py:291-314 (:314 the three-key body; the union :292-297 grown to KeyVerifyError/KeyScopeError/SupersedeRefusedError); body keys EXPECTED/FOUND/NEXT_ACTION :106-108; ESCALATION :119
- MCP: _render_refusal mcp_server.py:259-274; _render_three_part :277-290 ("expected: … | found: … | next_action: …"); _refuse :293-312; _capped_halt :448-502 (the K=10 cap; ≤10 shortfalls pass through VERBATIM :496-497)
- Web: _fields web.py:451-467 (the one read point — the body is the source, the web renders, never authors); _refuse_fragment :503-523; _unknown :470-485; _auth_page :488-500

THE CLI'S REFUSAL PATH (cli.py:486-536 command()): the exit-code mapping — :527-529 ExhaustedQueue BY TYPE → str(done) on STDOUT → EXIT_OK (0); :530-532 the four-family tuple → _report_error on stderr → EXIT_REFUSED (1); :533-535 except Exception → traceback verbatim → EXIT_UNEXPECTED (2); SystemExit propagates UNTOUCHED (:497-499 — argparse's own exit 2 by construction). Constants :91-93 (0/1/2).

THE SERVICE'S JSON BODY: route catch tables — register :498-504 (StoreRefusedError→404 :500-501; VotesRefusedError→422 :502-503; 201 :504); serve :536-553 (404 :538-539; 422 :540-541; the DONE 200 body :542-544 {DONE: True + the three fields}); votes :600-607 (404 :600-601; 422 :602-603; SupersedeRefusedError→403 :604-605; the ack 200 :606-607); census :627-634 (404 :629-630; 422 :631-632); rank :666-678 (404 :668-669; 422 :670-671; TallyRefusedError→409 :672-673). App-level handlers — rebadge :317-365 (RequestValidationError→400, the family grammar CONSTRUCTED :362-365); fold :368-393 (Exception→500, the crash envelope: expected the method+path :389, found type+message verbatim :392, next_action ESCALATION :119/:392; Starlette re-raises — the traceback in uvicorn's LOG channel, never the body :377-378); refuse :403-439 (StarletteHTTPException→404/405, next_action the route table :438); refuse_key :442-449 (KeyVerifyError→401, render_refusal); refuse_scope :452-459 (KeyScopeError→403, render_refusal).

THE WEB'S RENDERED PAGE: the proxy web.py:389-394 (httpx2.ASGITransport, raise_app_exceptions=False — the service's fold envelope rides as a RESPONSE, never an exception at the child); _fields :451-467 reads the wire's three fields as data; the lanes — _auth_page :488-500 (the 401/403 PAGE, "the service's OWN three fields verbatim", status _UNAUTHORIZED/_FORBIDDEN :499); _unknown :470-485 (the 404 page, the live set in found); _refuse_fragment :503-523 (the fragment at 200 — the refusal SEEN, never a silent OK); the child's own handlers — refuse :526-556 (404/405 in the family grammar, UNION_LANES :555); fold :559-590 (the child's own catch-all: fragment lane at 200 :583-584, page lane the honest 500 :585-590); refuse_csrf :593-612 (the CSRF refusal fragment at 200 — never the fold's clothes); the CSRF guard's mint :282-291 (found "absent-or-mismatched" — the elision discipline).

THE MCP'S REFUSAL MAPPING: _refuse :293-312 (StoreRefusedError => NotFound — the 404 lineage; VotesRefusedError => InvalidInput — the 422 lineage); the catch sites — serve :553-555 (ExhaustedQueue → NextOutcome done=True carrying the three fields, the model :210-220; the render :554); votes.cast :610-611 (the family tuple → _refuse) + :612-615 (SupersedeRefusedError => PermissionDenied, the three-part payload :613-615); census :626-627; tally :646-647 (TallyRefusedError → _capped_halt) + :648-649; the auth door mcp_auth.py:174-177 (KeyVerifyError → None — the ONE channel; the framework's unauthorized lineage).

## (3) THE EXIT-CODE BOUNDARY

HOLDS: the four typed families caught at cli.py:530 → exit 1; DONE :527 → exit 0 (never an error); argparse's SystemExit propagates (:497-499); never 0-on-refused.

LEAKS — THE FIFTH REFUSAL, VERIFIED AT THE COMPOSITION'S NAMED LINE: cli.py:530 today reads exactly `except (StoreRefusedError, VotesRefusedError, TallyRefusedError, KeyStoreRefusedError) as refusal:` — SupersedeRefusedError ABSENT from the tuple; votes.py:175 parents it DIRECTLY to Exception (not VotesRefusedError), so the tuple cannot catch it; it falls through to :533 `except Exception:` → :534 traceback.print_exc() → :535 EXIT_UNEXPECTED (2). The module docstring names the lane honestly (cli.py:14-17: "The door's FIFTH typed refusal — SupersedeRefusedError, the supersedes author mismatch — rides this tier's exit-2 unexpected lane (the service maps it 403, the mcp door PermissionDenied; the channel named honestly, never hidden)"). The service catches it BY TYPE (service.py:604-605 → 403); the MCP BY TYPE (mcp_server.py:612-615 → PermissionDenied); the CLI ALONE rides the unexpected lane. AND an absence stated as a finding: NO test in tests/ references SupersedeRefusedError (grep: zero matches) — the fall-through unpinned at the suite.

## SPEC-VS-BYTES — THE HONEST VERDICT PER PART

IMPLEMENTED claims: (i) the three-part form — HELD TODAY, WIDER than the spec's four (nine classes carry the grammar, all rendering "refused — expected: … | found: … | next: …" at construction); (ii) the catalog principle — HELD (the declared verdict set named in the door's refusal, test_votes.py:253-255; the missing-file refusal's live set — service.py:24-25, run_store.py:173-184; votes.py:227-287 naming the module's public types); (iii) the honest exit — HELD with ONE NAMED LEAK (the fifth refusal rides exit 2 — the boundary's hole at cli.py:530, docstring-named, suite-unpinned); (iv) deterministic, tested refusals — HELD (52 three-field assertion sites across test_registry.py:38-118, test_votes.py:171-403, test_tally.py:136-510, test_session.py:93-182, test_key_verify.py:81-165, test_mcp_auth.py:227-228); (v) the "Refuses when" doc contract — HELD (five-field docstrings on every class and render helper cited above).

GAPS: (1) the crash envelope — LANDED AT THE SERVICE FACE (service.py:368-393 + the web child's own fold web.py:559-590), the spec's named next boundary taken; the CLI's exit-2 channel STILL renders the raw traceback (cli.py:533-535) — the spec's CLI-half statement remains true at the bytes, and the CLI's docstring rules that form the honest rendering (:496-497); (2) the durable refusal record — ABSENT (every render helper's "Touches: nothing" clause — service.py:310, web.py:460, mcp_server.py:268: the handlers render, never record; no refusal-logging write exists in src); (3) the keyword-only construction idiom — ABSENT (nine positional constructors, cited); (4) the aggregate refusal's form — ABSENT (no count+first-repair construction; the nearest kin the tally halt's full enumeration, its MCP variant capped at ten — mcp_server.py:448-502); (5) the fourth rendering surface — ABSENT as the log/record channel (console cli.py:139, docs the docstrings, wire service.py:314 landed; the page web.py:488-523 and the MCP's structured mapping mcp_server.py:274/:290 landed as widenings beyond the spec's own count; the durable record channel rides gap 2).

## READ-BACK CONFIRMED

Confirmed at the bytes: the spec quoted verbatim from the tool's own read (the refusal at my first query shape — "--id" the legal form — itself a live demonstration of the protocol under analysis); every class's constructor and message line read directly (registry.py:89-133, votes.py:144-205, tally.py:122-150, run_store.py:77-108, key_store.py:65-95, key_verify.py:41-113, session.py:60-101, web.py:207-229); the CLI's mapping read at :486-536 with the constants :91-93; the service's handlers and catch tables read at :280-470 and :490-678; the web's readers/lanes/handlers read at :445-612 plus the proxy :389-394; the MCP's render/mapping/catch sites read at :205-320, :440-524, :595-665; the auth door mcp_auth.py:165-189; the tests' assertions grepped (52 sites); SupersedeRefusedError's suite-absence grepped (zero matches); policy.py's no-class law read at :58/:80. READ-ONLY held; no file touched; this report the packet's only store write.
