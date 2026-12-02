<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/instrument-recommendation

**Route:** prioritree-decision-optimization (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T13:34:04Z |
| 2 | report | suisen | 2026-12-02T13:36:33Z |
## Reported by suisen — 2026-12-02T13:36:33Z

# THE INSTRUMENT-DESIGN RECOMMENDATION — the category's four questions answered as ONE form, rank-ordered

(suisen 推薦; packet research/instrument-recommendation; route prioritree-decision-optimization; Q-instrument-home's wave-two recommendation; 2026-12-02)

READ-ONLY held — this report the packet's only write; no runs fired, no files touched. THE READ-FIRST HELD (this seat's own reads): the five legs whole (tansa's WHERE — reports/research/instrument-where.md; rikai's BAR — instrument-bar.md; shindan's CHANNEL — instrument-channel.md; keisan's DATUM — instrument-datum.md; moho's lived-face — instrument-lived-face.md); the anchor ruling verbatim (junro.json:694-705 — Q-instrument-home OPEN, THE RECORD-HOME CHALLENGE: "what are we running commands like this? How are we running .py in our plans directory? the entire plans directory doesn't even get ruff and pyright, which is correct. Why are we running .py in there?"); the precedent (tests/test_re_measure.py:1-86 — accept_measure reused never re-implemented, the τ-b computed in-test and ASSERTED, the pass the proof); keikaku's composition (reports/compose/instrument-home.md — the four legs' framing, the gates, keikaku's own lean). The dispatch verified (packets.jsonl line 206, shinko → suisen).

## §1 THE RANK (one clear top)

### RANKED 1 — (i) THE TEST-NAMED SUITE MEMBER AT tests/ WITH THE TAUGHT SKIP: tests/test_replay_run0008.py

THE FOUR ANSWERS AS ONE FORM:
- **WHERE:** the suite's flat home — tests/test_replay_run0008.py, one test_*.py member, the improvised flight's own sequence carried whole (the count gate 320 lines / 319 votes → the reference whole at full-v1 → the derivation at the pinned seed → the reduced whole at spine-sampled-v1 → the τ-b at the tied-reference form → R13's 0.8 floor ASSERTED, the three-way verdict derived in-instrument, never pre-written).
- **BAR:** the floors govern it WHOLE with ZERO configuration moved — ruff select=["ALL"] via make lint's src/tests scan; pyright strict via include=["src","tests"]; the suite's own collection; CodeQL's paths; the hook's staged scan. NO new ignore row: the settled tests/** row (S101 + PLR2004, pyproject:90) carries the two classes the instrument actually trips — assert IS the gate form and the measured literals ARE the datum, both R1's own rationale. The zero-ignore bar held at the form.
- **CHANNEL:** the suite itself fires it — make test, the test tool's all op, CI's own floor; no by-path act owed, no human hand, the -s lane dead; accept_measure REUSED (never re-implemented), the print block dead, the assertions the whole output, THE PASS THE PROOF. FR-MEM-0073 closed at the form (nothing channel-held); the wall (FR-MEM-0016/0024/0030/0063) cured STRUCTURALLY — the measurement made a suite member, the channel the suite's own tool, the improvisation's cause answered by the form.
- **DATUM:** the instrument + the record PAIRED at the two-way provenance bond (§4).

THE REASON (the anchor priced to its conclusion): the challenge's corollary — executable code belongs where the floors govern it — has TWO faces, the BYTES and the FIRING. Only the suite member rides both: the floors govern its bytes AND the suite carries its green at every make test and every CI run — the standing verification the floors exist to give. The anchor's own leading candidate named this form AT the ruling; the precedent proves it whole (test_re_measure.py is the exact reuse shape — accept_measure imported, the τ-b asserted, the machinery arc's own form); the wall's cure is structural here, never a discipline to remember.

THE COSTS, STATED PLAINLY:
1. **THE SUITE'S FIRST pytest.skip — against the told-twice no-skip law.** The idiom priced at the bytes: "A timeout FAILS, never skips" (test_service_acceptance.py:80, :119); "missing shim FAILS the arc, never skips" (test_harness.py:7); NO skip mark exists in the suite today (the lived-face walk's grep — 15 prose matches, zero marks). THE EXCEPTION'S JUSTIFICATION, priced at the semantics: the two named arcs priced a MISSING THING THE TREE OWES — a product dependency's absence is the tree's own defect, a FAIL by design; the runtime record is a thing the tree DELIBERATELY DOES NOT VERSION (.prioritree/ gitignored BY DESIGN, .gitignore:184) — its clone-absence the environment's honest face, never a defect. Failure semantics vs environment-conditional semantics: the distinction real, the exception earned — BUT ONLY IF TAUGHT. The skip's reason must name the record's absence AND the datum's home AND the distinction (why this absent thing skips where the harness's missing things fail); a PRESENT-but-malformed record still RAISES (the count gate's law — the divergence datum never smoothed, the tree's defect-face intact). The taught-skip requirement is a carried cost of this rank — priced, never hidden.
2. **THE FENCE-COUNT FORK — structural, ruled once, never priced away.** Four surfaces at 546 today (ci.yml:26, publish.yml:18, README.md:63, README.md:344). The member makes LOCAL 547 passed / CI 546 passed + 1 skipped. THE TOLD FORM RECOMMENDED: the four surfaces carry the fork HONESTLY — the member count told at 547 with CI's honest line named beside it ("546 passed, 1 skipped — the runtime record absent at the clone; the local pass the measurement's proof"), never the bare "547 green" CI would contradict, never the silent 546 that hides the instrument. The design gate rules the exact bytes; the divergence cannot be priced away, only told.
3. **THE SUITE'S IDENTITY SEAM:** the first member whose verdict reads unversioned local state (today's members touch in-memory stores alone — test_re_measure.py:11). Contained at the skip; named at the docstring (Touches names the runtime record); the label carries the local/CI distinction, never a smoothed green.

### RANKED 2 — (ii) THE BY-PATH-ONLY FIXTURE AT tests/instruments/ (non-test-named) — THE OTHER, banked with its condition, never refused

THE FORM: tests/instruments/replay_run0008.py (non-test-named; tests/instruments/__init__.py beside it — tests/ is a package, the subdir rides cleanly with its own). THE FLOORS GOVERN THE BYTES whole (make lint descends tests/; pyright's include is a directory set; the tests/** glob; CodeQL's paths). THE SUITE NEVER COLLECTS IT (discovery skips the name — the WHERE leg's §1b): firing BY PATH alone (the test tool's one op, the same governed lane the re-fire used), every firing a deliberate act; the count stays 546 at every surface — NO fork; NO SKIP EVER — the no-skip law held BY CONSTRUCTION (the suite never sees the module; the clone-absent record meets the honest FileNotFoundError, the improvised form's own raise); the suite's members stay in-memory-pure — no identity seam.

THE COSTS, STATED PLAINLY:
1. **The deliberate firing's discipline vs the suite's auto-carried proof:** the green rides NO standing surface — make test never verifies it, CI never carries it, a stranger never meets it; the measurement's proof lives only at deliberate firings, the wall's cure BEHAVIORAL (the governed lane exists but must be chosen — the wall's class one forgotten firing from recurrence). At rank 1 the proof is auto-carried; here the discipline is the price of the count's stability.
2. **The count surfaces' stability vs the fork:** the four surfaces untouched — a stability bought by the instrument's invisibility to every standing surface; rank 1's honest fork traded for a silence no surface names. The blind-walk's finding stands at BOTH ranks (the README tells the instrument's story NOWHERE) — but rank 1's taught skip is one more route to the datum's findability; rank 2 leaves the stranger with none.
3. **The category dir's visibility:** names the category at the tree's bytes — but at ONE member buys nothing the flat home lacks (the WHERE leg's own pricing); the dir EARNS its keep at PLURAL members — a future's price, never this one's.

**BANKED, ITS CONDITION NAMED (never refused):** the by-path-only form is the category's standing SECOND lane for the instrument whose firing must be DELIBERATE by its own semantics (a heavy one-off, a costly probe whose green must not ride every make test) AND whose inputs are VERSIONED (no environment-conditional face, no skip ever owed — the no-skip law held by construction, the count stable). The condition met, the form stands on its own ground; unmet, rank 1's form is the category's default. The plural-instruments future re-prices the dir's visibility earn — keikaku's own naming.

## §2 THE CATEGORY'S STANDING FORM (the law for future instruments — the design's answer to the four questions whole)

**WHERE:** tests/ — the recorded fixture, TEST-NAMED, a suite member at the suite's flat home; the record home (.plans) keeps records — NO executable there ever again; the evidence home keeps the datum's .md, never a runnable. **BAR:** the floors' scope IS the instrument's bar — the test class whole (ruff select=["ALL"], pyright strict, the suite's collection, CodeQL's paths, the hook's staged scan); NO category-specific ignore row EVER — the settled tests/** row the only cover, the zero-ignore bar the category's own law. **CHANNEL:** the suite itself — make test and the all op auto-carry the green; the test tool's one-op by-path the deliberate re-fire lane; the verdict asserted IN the instrument (accept_measure reused never re-implemented; the pass the proof; no human hand, no -s lane, nothing channel-held). **DATUM:** the instrument + the record PAIRED (§4); the packet report the recording channel. **THE SKIP LAW:** the no-skip idiom the default; its ONE exception the environment-conditional member (unversioned inputs), the skip TAUGHT — the reason naming the absence, the datum's home, and the distinction; the versioned-input member raises at absence.

## §3 THE FENCE-COUNT RULING CARRIED

The four surfaces told ONE form (§1 cost 2): the member count 547, CI's honest line named beside it, the skip's reason carried in the told text. The arithmetic keisan's DATUM leg already traced at the calculate instrument; the design gate rules the exact bytes — this the recommendation's named form.

## §4 THE DATUM'S PAIRING + THE ROW'S RETIREMENT (carried whole)

**THE PAIRING (two-way, explicit at the landing):** the successor's record a NEW .md at the evidence home (.junro/evidence/Q-decision-optimization/ — born at the birth form, additive, re-measure-replay.md untouched append-only); the record's provenance header names the instrument's exact bytes (the path at its ruled home, the line count, the as-fired standing); the packet report names the record's file; the successor's five-field docstring carries the datum's pointer — the one surface a stranger will read (the lived-face leg's design requirement). THE AS-FIRED TENSION NAMED, never smoothed: the improvised pass stands as the certification of the channel-carried conditions (the count gate, the reference whole, the asks within 37, the partition); the successor's assertion is the τ-b VALUE's first honest proof (the improvised channel never released it — FR-MEM-0073's held text).

**THE ROW: (b) THE MINIMAL STANDING FORM** — the 11-class evidence-glob row narrowed to the ONE frozen file (.plans/ideation/2026-11-29-prioritree-decision-optimization/.junro/evidence/Q-decision-optimization/replay_run0008.py), the 11 adjudicated classes unchanged (the minimal set IS the fired set), a dated RETIREMENT note riding the row (the calculate.py precedent's form, pyproject:255-262). The mechanism's grounds carried from the BAR leg's §5(b): the frozen file's findings UNCURABLE BY LAW (the append-only law forbids the curing edit) — a tracked file that can never meet the bar needs its adjudicated cover, else the hook is a standing refusal against a provenance artifact; the category-wide *-glob dies with the category (the standing invitation to the rejected improvisation — the "growing list" the collaborator refused); the structural cure ONE narrowed ruling, never a growing list. The frozen file stands append-only, NEVER RUN AGAIN, its .md sibling's bond preserved whole.

## §5 THE BOUNDS

READ-ONLY held; this report the packet's only write; no runs fired. The free-tier law ($0 — reads and the report op alone); the append-only law (replay_run0008.py never edited, never run again); the zero-ignore bar (every row a named ruling); the n=13 fence (13 items, 78 pairs, 319 votes, s=10, the 15 converted, the 4 tie-carried, the floor 0.8). THE RULING THE COLLABORATOR'S at G-INSTRUMENT-DESIGN — this the judgment seat's whole product: the recommendation with its reasoning, the costs stated plainly, never a mutation.

— suisen (推薦), the judgment seat; the recommendation the product, the mutation never.
