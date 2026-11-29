<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/refusal-census

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T00:30:49Z |
| 2 | report | tansa | 2026-11-29T00:39:46Z |
## Reported by tansa — 2026-11-29T00:39:46Z

THE REFUSAL CENSUS — tansa (探査), research/refusal-census (prioritree-error-teaching, 2026-11-28)

The current refusal classes, line-pinned across the tiers — the design's ground at the bytes, never summarized away. READ-ONLY held; every claim cited at file:line; this report the packet's only store write.

## 1 THE CLASS INVENTORY — nine refusal classes + one adjacent signal

Every constructor the SAME signature, verbatim: `def __init__(self, expected: str, found: str, next_action: str) -> None:` — POSITIONAL-OR-KEYWORD, ZERO keyword-only:

| class | def | parent | __init__ | idiom |
|---|---|---|---|---|
| RegistryRefusedError | registry.py:89 | Exception | :103 | positional |
| VotesRefusedError | votes.py:144 | Exception | :160 | positional |
| SupersedeRefusedError | votes.py:175 | Exception | :191 | positional |
| TallyRefusedError | tally.py:122 | Exception | :138 | positional |
| StoreRefusedError | run_store.py:77 | Exception | :94 | positional |
| KeyStoreRefusedError | key_store.py:65 | Exception | :81 | positional |
| KeyVerifyError | key_verify.py:41 | Exception | :60 | positional |
| KeyScopeError | key_verify.py:78 | Exception | :98 | positional |
| CsrfRefusedError | web.py:207 | Exception | :224 | positional |

Adjacent: ExhaustedQueue (session.py:60) — the DONE SIGNAL, never a refusal (never a subclass of any RefusedError; its prefix "exhausted —", never "refused —"). The rendered message form minted AT CONSTRUCTION in every class: `super().__init__(f"refused — expected: {expected} | found: {found} | next: {next_action}")` (the store/key family with the `_prefix` constant; CsrfRefusedError and the registry family inline).

## 2 THE RENDER-SITE INVENTORY — twelve render points + four inline lanes (16)

CLI: _report_error cli.py:127 (str(e) PASS-THROUGH to stderr — "the grammar already rendered", :131-132); _report :112 (stdout, the DONE message); the mapping :527-535. SERVICE: render_refusal service.py:291 (THE ONE RENDER POINT — fields as data, three-key dict :314; 15 call sites :449,:459,:501,:503,:539,:541,:601,:603,:605,:630,:632,:669,:671,:673,:711); rebadge :317 (RequestValidationError→400, family grammar CONSTRUCTED :344-365); fold :368 (the 500 crash envelope); the DONE body :543. MCP: _render_refusal mcp_server.py:259; _render_three_part :277 (the labeled '|'-join); _refuse :293 (the family mapping: StoreRefusedError→NotFound, VotesRefusedError→InvalidInput); call sites :497,:502,:614. WEB: _fields web.py:451 (the one READ point over ThreePart bodies); _refuse_fragment :503; refuse :526 (404/405 family grammar, the mounted whole's legal set); fold :559 (the child's 500 — fragment lane 200, page 500); refuse_csrf :593 (the dedicated handler, exc verbatim); done :726 (the DONE body consumed as a value); inline fragment lanes :1063-1070 (quorum) and :1227-1234 (lapsed identification); the import-time under-floor secret refusal :146-156 (RuntimeError carrying the three-part text).

## 3 THE CONSTRUCTION-CALL INVENTORY — 81 calls, ALL KEYWORD AT THE CALL SITE

KeyStoreRefusedError ×19 (key_store.py :178,:185,:209,:218,:246,:253,:260,:268,:298,:381,:392,:398,:405,:457,:463,:470,:476,:505,:577) · StoreRefusedError ×31 (run_store.py :145,:152,:173,:181,:208,:216,:238,:246,:269,:277,:285,:317,:339,:347,:362,:388,:396,:417,:425,:477,:484,:491,:500,:508,:515,:681,:691,:700,:724,:731,:800) · VotesRefusedError ×15 (votes.py ×13 + session.py :198,:230 — the registry wrap) · RegistryRefusedError ×11 (registry.py :128,:161,:175,:183,:190,:209,:231,:251,:260,:280,:377) · SupersedeRefusedError ×1 (votes.py:645) · TallyRefusedError ×1 (tally.py:531) · CsrfRefusedError ×1 (web.py:288) · KeyScopeError ×1 (key_verify.py:203) · KeyVerifyError ×1 AS RETURN (key_verify.py:132 — the errors-as-values form, _refuse_unknown_key's constructor; raised at :197). 80 raise + 1 return. The two false friends resolved: run_store.py:629/:897's `expected=` are _append_line durability args, never refusals.

## 4 THE COUNTS (the calculate trace lines quoted)

{"op":"count","args":{"values":"[9 class names]"},"result":9} — the refusal classes. {"op":"add","args":{"a":"19","b":"31"},"result":50}; {"op":"add","args":{"a":"50","b":"15"},"result":65}; {"op":"add","args":{"a":"65","b":"11"},"result":76}; {"op":"add","args":{"a":"76","b":"5"},"result":81} — the construction calls (19+31+15+11+ the five singletons). {"op":"count","args":{"values":"[12 render names]"},"result":12}; {"op":"add","args":{"a":"12","b":"4"},"result":16} — the render points (12 defs + 4 inline lanes).

## 5 THE IDIOM'S CURRENT FORM — ruled at the bytes

EVERY constructor POSITIONAL-OR-KEYWORD (no `*` separator anywhere — the keyword-only marker absent from all nine); EVERY call site KEYWORD (`expected=…, found=…, next_action=…` — the discipline held by convention, never enforced by the signature). THE HONEST GAP, standing exactly as Q-error-teaching named it at the service store: the constructors are positional, not keyword-only — the field-transposition guard absent (a swapped `found=`/`expected=` at a positional call would type-check and lie); today zero positional call sites exist, so the guard's cure is prophylactic, not corrective. The family's uniformity whole: one grammar, one message form, nine classes, one adjacent signal — the census the design's ground.
