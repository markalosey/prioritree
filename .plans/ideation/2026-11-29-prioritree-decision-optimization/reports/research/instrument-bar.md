<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/instrument-bar

**Route:** prioritree-decision-optimization (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T13:26:27Z |
| 2 | report | rikai | 2026-12-02T13:30:15Z |
## Reported by rikai — 2026-12-02T13:30:15Z

# THE BAR LEG — the floors' scopes reconciled at the category law (rikai 理解; packet research/instrument-bar; route prioritree-decision-optimization; Q-instrument-home's BAR leg; 2026-12-02)

THE PRIMARY ACT HELD: the two floors' scopes reconciled at the bytes, FR-MEM-0063's collision named at the mechanism, the category law priced at the designed home, the 11-class evidence-glob row's three retirement forms priced with this seat's read named (the ruling the design gate's), the pyright question closed. READ-ONLY held — this report the packet's only write.

## §0 THE READ-FIRST HELD (the ground read whole, this seat's own reads)

(1) The question's record + the anchor ruling — junro.json:694-705 (Q-instrument-home open, the four questions WHERE/BAR/CHANNEL/DATUM; the constraint ground at :696 naming the scopes' collision) + :667 (THE RECORD-HOME CHALLENGE, the anchor: .plans the record home, the floors excluding it correct by design, executable code there an improvisation never a category). (2) The hook's grammar — .githooks/pre-commit whole (53 l.): the staged-scan's reach (:24), the two gates' forms (pyright 0/0/0 :30-31; ruff zero findings :42-43), the bypass (:20-22, its designed lane named :17-18). (3) The floors' scopes — Makefile:15-22 (test/lint/typecheck) + pyproject.toml:73-83 ([tool.ruff], select=["ALL"] at :83), :85-340 (the per-file-ignores rows), :287-311 (the 11-class evidence-glob row + its ruling comment), :345-359 ([tool.pyright], include=["src","tests"] at :356). (4) keikaku's composition — reports/compose/instrument-home.md:30 (§2.2, the BAR leg's framing: the scopes as read, the category law, the row's fate per amendment #28, the zero-ignore bar). (5) The improvised instrument — replay_run0008.py:1-40 (the five-field docstring: pytest-by-path, never a suite member, the clone-absent runtime record's honest raise). FR-MEM-0063 read at the ledger via the friction read op (jikko, 2026-12-01, open — the collision's own record). The dispatch verified: packets.jsonl line 198 (shinko → rikai, 2026-12-02T13:26:27Z).

## §1 THE HOOK'S SCOPE — every staged ACM .py, any path in the tree

- THE SET (:24): git diff --cached --name-only --diff-filter=ACM | grep '\.py$' — the staged set, status Added/Copied/Modified only, every path ending .py ANYWHERE in the tree (no src/tests fence; .plans included). Empty set → exit 0 (:26-28): non-.py commits skip both checks; deletions/renames ride outside the filter. The set passes unquoted (:30, :42) — word-split into one argv element per staged path.
- GATE 1 — pyright (:30-39): uv run pyright over the staged paths, the bar "0 errors, 0 warnings, 0 informations" (:31) — a warning an error waiting to happen (:5-7). The invocation names files EXPLICITLY: pyright's include set never gates it (the include governs the bare discovery invocation alone, §2). The proof in the row's own record: the evidence .py passed "Pyright strict 0/0/0 outright — no lane exists, the replay proved it meetable" (pyproject:307-308) — the hook's fire CHECKED the .plans file the include set never names.
- GATE 2 — ruff (:41-51): uv run ruff check over the staged paths, zero findings, the zero-ignore LAW named in the refusal text (:47-48). Ruff reads the tree's pyproject BY PATH: select=["ALL"] (pyproject:83) + the per-file-ignores (:85-340) — the evidence-glob row (:311) applies to a staged evidence .py THROUGH the hook, whether make lint ever names it or not.
- THE BYPASS (:17-22): PRIORITREE_HOOK_BYPASS=1 skips all checks — designed for bootstrap and coordinator-run bulk commits, preferred over --no-verify.

## §2 THE FLOOR'S SCOPE — src/tests fixed, the include set the governor

- make lint (Makefile:18-19): uv run ruff check src/ tests/ — src/tests only; a .plans path outside it by construction.
- make typecheck (Makefile:21-22): bare uv run pyright — the discovery governed by pyproject:356 include=["src","tests"]; the same fence.
- make test (Makefile:15-16): bare uv run pytest — the suite's own discovery (tests/).
- The division of labor, the row's own words (pyproject:308-309): "The floor/CI never scan .plans (correct: records, never product); the hook the bar-bearer by design."

## §3 THE COLLISION NAMED AT THE MECHANISM (FR-MEM-0063's ground)

The evidence tier lives in the GAP between the two instruments: a .py at .plans/**/.junro/evidence/ rides the HOOK's reach whenever staged (:24 — any path) and never rides the FLOOR (make lint's src/tests; pyright's include; the suite's discovery) — the question's own constraint ground (junro.json:696: "the pre-commit hook scans ALL staged .py while make lint scans src/tests only — the two instruments' scopes never reconciled at a category ruling").

FR-MEM-0063 (the friction read; jikko, 2026-12-01, open): the dispatched act — a file-scoped uv run ruff check on replay_run0008.py, authored in the hook's own staged-scan form (pre-commit:42's shape) — assumed an execution surface the seat's pack does not carry: the seat's only ruff lane is make lint (src/tests; Makefile:18-19), the .plans path outside EVERY ruff-carrying act's scope; the nearest legal act fired instead ("All checks passed!" over src/ tests/ — never seeing the file). THE MECHANISM: the hook's reach assumes the shell's surface; the seats' fixed-argv acts follow the FLOOR's scope, not the hook's — the scopes' divergence surfacing as a capability wall (the FR-MEM-0016 precedent's class), the file's post-ruling finding list producible at the collaborator's shell alone. THE COLLISION'S SETTLEMENT AT THE CATEGORY: the designed member lives inside BOTH scopes (tests/, §4), no designed member ever again lives in the gap, and the gap's one frozen resident keeps its adjudicated cover (§5) — the two instruments reconciled because nothing designed lives where only the hook sees.

## §4 THE CATEGORY LAW PRICED — the instrument's bar at the designed home

THE DESIGNED HOME (the anchor's leading candidate, junro.json:667; keikaku's lean, composition §7): THE RECORDED FIXTURE AT tests/ — the floors govern it WHOLE BY CONSTRUCTION, three surfaces at once: ruff (tests/ inside make lint's src/tests, Makefile:18-19), pyright (tests/ inside the include set, pyproject:356), the suite (pytest's test_*.py discovery under tests/, Makefile:15-16) — plus the hook's staged scan (:24) naming it whenever staged. NO IGNORE ROW OWED: the fixture rides the tree's existing general test-tier rulings (tests/** = ["S101", "PLR2004"], pyproject:90 — assert IS the instrument's gate form, R1's own rationale; the measured literals ARE the datum, PLR2004's own rationale at the fixture tier), never a category-specific row; the successor's assertion shape (the channel leg's ruled form — the verdict asserted, the pass the proof) keeps the print class dead — no T201 owed, no new entry at all. THE CATEGORY LAW'S FORM: product vs test vs instrument — at the designed home the instrument's class IS the test class (a recorded fixture, a suite member); no third class, no third scope, no third bar. The floors' scope IS the instrument's bar. The zero-ignore bar held the composition's way (§2.2): the successor form that needs no row is the design's preference — and the fixture needs none.

## §5 THE 11-CLASS EVIDENCE-GLOB ROW'S RETIREMENT — the three forms priced, this seat's read named

THE ROW TODAY (pyproject:287-311): ".plans/ideation/*/.junro/evidence/*/*.py" = ["INP001","TRY003","EM101","EM102","COM812","S101","PLR2004","T201","TC001","TRY004","PT018"] — the ruling comment recording the 2026-12-01 verbatim fire (37 findings, 11 classes, every class adjudicated against the output's own instances — the premise-law violation cured at the fire, never again a hypothesis). THE ROW STANDS TODAY FOR THE IMPROVISED FILE'S LINT SURFACE — the frozen file's cover at the hook's reach alone.

THE FILE'S POST-RETIREMENT STANDING (the anchor, junro.json:667; the composition §5-6): replay_run0008.py stands APPEND-ONLY at the evidence home as the refused datum's provenance, NEVER RUN AGAIN — its bytes frozen, the fired bytes the datum, kensho's byte-identical reproduction the proof (pyproject:303-306); the three style classes "RULED, never cured" (:303) — the append-only law FORBIDS the edit that would cure them.

(a) THE ROW STANDS WHOLE: the frozen file keeps its cover — but the category-wide glob (* at every effort's evidence home) licenses EVERY FUTURE .py dropped at any evidence home: the standing invitation to the exact improvisation the anchor rejected, the "growing list" the collaborator refused (amendment #28: "structural cure is one ruling instead of a growing list"). The calculate.py precedent (pyproject:255-263) is NOT this form — there the file is GONE, the row inert as pure record; here the glob stays live for future tenancy. Price: the retired category keeps its standing license.

(b) THE ROW'S MINIMAL STANDING FORM: the glob narrowed to the ONE frozen file (.plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/replay_run0008.py), the 11 classes unchanged (adjudicated against the frozen bytes — the minimal set IS the fired set), a dated RETIREMENT note riding the row (the calculate.py RETIRED-note precedent's form, pyproject:255-262). Price: the frozen provenance keeps its honest cover; the category license dies (a future evidence .py meets the hook's bar raw — the honest refusal, no pre-licensed cover); the zero-ignore law held — a named ruling, the file named, never a convenience.

(c) THE ROW'S DELETION (the frozen status named at the record): the config carries no record-home cover at all. Price: the frozen file carries 37 adjudicated-but-uncurable findings — any future staging (a bulk re-add, a path move through ACM) trips the hook's refusal, the only lane the bypass (:17-18), the bar worked around rather than honestly met; the FR-MEM-0063 refusal-cycle class the lived datum; the beside-the-file adjudication dies (the store's record stands, never erased — the config's own record gone).

THIS SEAT'S READ — (b), the row's minimal standing form. The mechanism's grounds: (1) the frozen file's findings are UNCURABLE BY LAW — a tracked file that can never meet the bar needs its adjudicated cover, else the hook is a standing refusal against a provenance artifact; (2) the category license must die with the category — the glob's *-reach IS the rejected category's standing form; (3) the structural cure is ONE narrowed ruling, not a growing list — the collaborator's own law honored at the config. The design gate (G-INSTRUMENT-DESIGN) rules; this the mechanism's pricing, never a judgment of the work.

## §6 THE PYRIGHT QUESTION CLOSED

No per-file lane exists for pyright anywhere in the tree — [tool.pyright] (pyproject:345-359) carries typeCheckingMode="strict" (:346), enableTypeIgnoreComments=false (:347), include=["src","tests"] (:356); pyright's grammar has no per-file-ignores at all. NONE IS OWED AT EITHER TIER: the evidence tier needed none (the improvised file passed strict 0/0/0 outright at the hook's fire — pyproject:307-308, the replay's own proof); the designed home needs none by construction (the fixture at tests/ rides the include set — the bare uv run pyright of make typecheck, Makefile:21-22, governs it whole; the hook names it besides, :30). THE QUESTION CLOSED: no evidence-tier pyright lane today, none minted — the include set the only lane, the designed fixture inside it whole.

## §7 THE BOUNDS CARRIED

READ-ONLY held — this report the packet's only write; no runs fired, no files touched. The append-only law (the frozen file stands, never edited, never run again); the zero-ignore bar (every row a named ruling — the read's own form); the free-tier law ($0 — reads and the report op alone). The stop condition met at the filing + the return.
