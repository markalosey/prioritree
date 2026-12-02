<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesize/cycle-1

**Route:** prioritree-ux-loop (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T20:15:14Z |
| 2 | report | togo | 2026-12-02T20:26:42Z |
## Reported by togo — 2026-12-02T20:26:42Z

THE CYCLE-ONE BUILD BRIEF — the opening-flow cluster (route prioritree-ux-loop, increment synthesize/cycle-1; the scope: FR-UX-0001, FR-UX-0004, FR-UX-0005+0006, FR-UX-0003, FR-UX-0007 + the Shoelace form at the touched pages; togo's synthesis, the brief the SPEC — jikko applies the pieces verbatim, the floor green, the land)

§0 THE GROUND (cited, never re-derived)
- THE TWO RULINGS (Q-ux-loop, the store's open_questions): ruling 1 — the flow-cluster unit; obvious-proceed with product seams presented; CYCLE ONE'S SCOPE the opening-flow cluster with FR-UX-0002 (the auth wall) DELIBERATELY ITS OWN CYCLE (untouched here — no key surface, no mint surface, no auth-page change); the Shoelace depth (touched pages get the form); THE CLASS TOGGLE the ruled product seam: small, visible, human by default, the session remembering the last choice. Ruling 2 — THE PERMANENCE: SHOELACE IS THE UI UNIVERSE, permanent, whole, NO Web Awesome EVER (the library's own sunset notice is DEAD AT THE RULING — never carried at any record as an option, caveat, or migration candidate; any piece proposing it is out of grammar); the fit-map ruled whole — avatar, form controls, alert, animation, details, icon, drawer, progress-bar, ALL EIGHT in cycle one; the CDN pinned 2.20.1.
- THE PINNED DOCS (the source of truth, the collaborator's URLs fetched + extracted at the record): the eight components' extraction at /Users/marklosey/.local/share/opencode/tool-output/tool_23863d917001wM4VARWnuuOaWN — avatar (lines 1-117), form-controls (119-186), animation (188-296), details (298-415), icon (417-773), drawer (775-968), progress-bar (970-1178), alert (1180-1776). Every component usage below cites this extraction; the build cites the URLs at its report.
- THE COLLECTION (FR-UX namespace): 0001 (the ids demanded raw — the RUN id itself the mint's precedent: minted everywhere, never asked), 0003 (the hidden AUTH switch — the probe teaches states, never the command), 0004 (the identity's double ask — the register route writes no session, web.py:1032-1087), 0005 (THE CORROBORATION WALL, the full blocker: policy.py:97's floor [>=1 human AND >=1 llm] vs the browser's human-only form [web.py:1243's default], the first-open-pair law session.py:334-337 re-serving forever), 0006 (the off-track escape — folded into 0005: the cure IS the flow advancing), 0007 (the description lane — the manifest's (id,label) pair alone, "sometimes a word is not enough").

§1 FR-UX-0001 — THE IDS MINTED FROM LABELS (the files: web/templates/landing.html, src/prioritree/web.py, web/static/app.js, web/static/app.css)
THE FORM STOPS ASKING FOR IDS: landing.html's item rows become label-only (the item-id inputs GONE — every row: one sl-input name="item-label" + one optional sl-textarea name="item-description" [§5]); rows 1-2 required, 3-6 optional (the standing cardinality surface unchanged); the minted id taught live via each label input's help-text ("mints the id: coffee").
THE MINT AT THE WEB TIER — THE LAW (web.py, byte-level; new import `import re`; the naming law + five-field docstrings on every new symbol):
```python
_SLUG_DASHES: Final[re.Pattern[str]] = re.compile(r"[^a-z0-9]+")

def _slug(label: str) -> str:
    """Slug the label — the mint's root: trimmed, lowercased, non-alphanumerics to dashes, dash-trimmed."""
    return _SLUG_DASHES.sub("-", label.strip().lower()).strip("-")

def _mint_ids(labels: Sequence[str]) -> list[str]:
    """Mint the ids from the labels — the first slug free, collisions suffixed -2, -3 upward (first free)."""
    minted: set[str] = set()
    ids: list[str] = []
    for label in labels:
        base = _slug(label)
        candidate = base
        suffix = 1
        while candidate in minted:
            suffix += 1
            candidate = f"{base}-{suffix}"
        minted.add(candidate)
        ids.append(candidate)
    return ids
```
THE LAW'S CASES (the arcs' ground): "Coffee break!" -> "coffee-break"; "  Craft  " -> "craft"; "Craft","Craft","Craft" -> "craft","craft-2","craft-3"; "coffee","Coffee!" -> "coffee","coffee-2"; a literal "craft-2" landing after a minted "craft-2" scans to "craft-2-2" (deterministic, collision-free).
THE REGISTER ROUTE'S REWORK (web.py register, :1032-1087): read form.getlist("item-label") + form.getlist("item-description") (zip strict=False; both inputs render per row so the lists align); the kept rows = the non-empty labels (the standing blank-row skip); THE EMPTY-SLUG EDGE refused inline at 200 in the family grammar BEFORE the service (expected: "each item's label to mint an id — at least one letter or number (e.g. 'Coffee break' mints 'coffee-break')"; found: "the label {label!r} mints an empty id"; next_action: "give the item a label with a letter or a number in it, then re-send") via the existing _refuse_fragment; then _mint_ids over the kept labels; the rows posted = [minted_id, verbatim_label] (+ [description] when non-empty, §5). THE SERVICE CONTRACT UNCHANGED: [id,label] pairs still sent (the minted id the pair's first member), the CLI/MCP's explicit pairs standing — the additive law; the door's duplicate-id refusal unreachable at the web tier by construction (the mint dedupes).
THE SETCUSTOMVALIDITY EDGE TAUGHT INLINE (app.js, the pinned form-controls extraction :137-143 — "pass a non-empty string to the setCustomValidity() method... the form will not be submitted"): the register form's module script slugs each row's label on input — the empty slug => row.setCustomValidity("this label mints no id — include a letter or a number") (BLOCKS — the honest edge: the mint cannot cure it), the row styled via the docs' data-user-invalid discipline (app.css gains the [data-user-invalid]::part(base) border-color rule per the extraction :166); the non-empty slug => setCustomValidity("") + help-text "mints the id: {slug}" live, the duplicate roots previewing their suffixed forms (the same law client-side, the server the authority). THE TRADE-OFF CARRIED: exact-duplicate labels are NOT blocked at the form (the alternative reading) — the -2/-3 suffix IS the ruled cure, and blocking would contradict it; the live preview makes the suffixed mint visible at the edge instead. app.css: the .item-row inputs stack full-width (the label + the description per row).

§2 FR-UX-0004 — THE IDENTITY CARRIED (the file: web.py; the templates' substance unchanged)
THE REGISTER ROUTE WRITES THE SESSION: on the 201 arm (after outcome.status_code == _CREATED), _remember(request, operator_name) where operator_name = str(form.get("operator_id", "")).strip() — the name at _remember's form; the write rides ONLY the 201 (the empty name unreachable there: the service 422s it first); the epoch minted at the register act, the concurrent-tab cure intact (no per-render write, ever). THE JUDGE CARD PRE-STAMPED, THE SECOND ASK GONE: pair.html's conditional ask ({% if not remembered_name %}) never renders after a register — the sitting's header shows "voting as: {name}" (the existing line) with THE AVATAR (§6); ack.html UNTOUCHED.

§3 FR-UX-0005+0006 — THE CLASS TOGGLE, THE CORROBORATION DANCE, THE DRAWER, THE METER, THE ADVANCE
(3a) THE TOGGLE AT THE JUDGE CARD (web/templates/pair.html + app.js + app.css; the ruled seam): small, visible, human default, the session remembering the last choice. pair.html gains, INSIDE the form ABOVE the fieldset (after the hidden fields):
```html
<button type="button" class="class-toggle" id="class-toggle" aria-label="judging as {{ comparator_class }} — click to flip">
  <sl-avatar class="toggle-face" label="judging as {{ comparator_class }} — click to flip" style="--size: 2rem;">
    <sl-icon slot="icon" name="{{ 'cpu' if comparator_class == 'llm' else 'person' }}"></sl-icon>
  </sl-avatar>
  <span class="toggle-word">judging as: {{ comparator_class }}</span>
</button>
<input type="hidden" name="comparator_class" id="comparator-class" value="{{ comparator_class }}">
```
THE AVATAR'S FACE PER CLASS (the pinned avatar extraction :29-31, the icon slot): person for human, cpu for llm (Bootstrap Icons names, the default library per the icon extraction :469). app.js's flip (the existing document-level delegation pattern): a click listener on .class-toggle => the hidden field flips human<->llm, the sl-icon's name + the avatar's label + .toggle-word re-render to the new class. app.css: .class-toggle inline-flex, gap 0.35rem, background none, border none, cursor pointer, font inherit — SMALL AND VISIBLE, never decoration.
(3b) THE SESSION REMEMBERING (web.py): _SESSION_CLASS: Final[str] = "class" beside _SESSION_NAME/_SESSION_EPOCH (:169-171); every serve context (sitting :706-725, judge :879-900, pair fragment :1147-1165) gains "comparator_class": str(request.session.get(_SESSION_CLASS, "human")) — HUMAN DEFAULT; the vote route, on the 200 arm after the cast (web.py:1247's success path), writes request.session[_SESSION_CLASS] = the posted class — THE LAST CHOICE REMEMBERED, the epoch UNTOUCHED (never _remember — the identification act alone mints the epoch; the concurrent-tab cure holds).
(3c) THE HONEST STATE LANE — THE CORROBORATION QUERY (the data the drawer/meter/ack teach from; four files, the census lane's shape mirrored):
- session.py: a frozen dataclass CorroborationState (fields: pair_class_counts: Mapping[str, Mapping[str, int]] — the "a|b" string-keyed canonical form, every vocabulary class present 0-included [the tally.py:757 CoverageDatum precedent]; judged: int; total: int) + the op corroboration_state(run_id): read the manifest; census = self._ledger.read_vote_state; rollup = _counted_class_counts (THE COUNTED SET — a superseded vote's class NEVER corroborates, the standing law); the universe = schedule_pairs over the manifest's ids at derive_seed(run_id) — THE FULL SCHEDULED QUEUE (the same universe the legacy walk walks and the picker lists); judged = the pairs where census.per_pair_counts[pair] >= manifest.quorum AND not missing_classes(the pair's rollup) — THE WALK'S OWN OPEN-PAIR LAW COMPLEMENTED; total = len(universe). COMPARATOR_CLASSES + missing_classes imported from their one homes (votes.py:45, policy.py:69). THE RESIDUAL NAMED: policy-keyed runs (CLI/MCP-registered; the web form carries no policy knob) meter over the full queue — the licensed skips never close it; the policy runs' web meter is the named residual, the fix an earned act when that flow arrives. THE SERVE WALK ITSELF UNTOUCHED (session.py:270-340 read for the law, never edited — the flow advancing once corroborated is the walk's standing law, the toggle merely makes its llm leg reachable at the browser).
- run_store.py: the Persist read verb corroboration_state() delegating to self._session.corroboration_state(self._handle) (the manifest()/census() verbs' shape).
- service_store.py: the seam verb corroboration_state(run_id) — Lock(self._store_home), self._lock outermost, Persist.load(...).corroboration_state() (the census verb's shape verbatim).
- service.py: _CORROBORATION_PATH: Final[str] = "/runs/{run_id}/corroboration"; the GET route riding _StateDoor (THE STATE SCOPE — the census read's own class; NO new scope minted, the web's existing key reads it, AUTH=off passes bare); 200 {"pair_class_counts": {key: dict(classes)...}, "judged": int, "total": int}; StoreRefusedError => 404, VotesRefusedError => 422 (the catch table); _ROUTE_TABLE gains "GET {_CORROBORATION_PATH}" (content-in-configuration — the legal lanes taught).
(3d) THE WEB'S CONSULTS + CONTEXTS (web.py): a helper reading the route once (the canonical key "|".join(sorted((item_a, item_b))) over the body's pair_class_counts; missing_classes imported from prioritree.policy for the ack's wanted list [the ONE home, the MCP's own import precedent]); consulted at THREE points: the sitting route, the pair fragment route, the vote route's post-cast (after the manifest fetch). The contexts gain: pair_classes (the current pair's map), wanted_classes (sorted missing — the ack's teaching), judged, total, meter_value (round(100 * judged / total); total >= 1 by the >= 2-items floor), quorum, run_id (the stem), sitting_url (f"{request.base_url}runs/{stem}" — the register ack's own form, never a configured port). THE DEGRADE: a non-200 consult renders the state-home region with _fields' three fields (the family grammar at the region) — never a silent empty state; the ack without the consult renders no OOB regions (the drawer keeps its last state), the teaching degrades to "Recorded as {class}." (the residual named).
(3e) THE ACK'S DANCE TAUGHT (web/templates/vote-ack.html): the ack-line paragraph REPLACED by the inline alert form (the pinned alert extraction :1214-1229 — open REQUIRED for visibility, the icon slot, the variant) wrapped in the acceptance pulse (the pinned animation extraction :198/:226 — heartBeat IS a shown preset; play + duration + iterations):
```html
<sl-animation name="heartBeat" duration="1000" iterations="1" play>
  <sl-alert variant="success" open>
    <sl-icon slot="icon" name="check2-circle"></sl-icon>
    <span class="ack-line">{% if winner == 'prefer-a' %}You preferred {{ label_a }} (A) over {{ label_b }} (B).{% elif winner == 'prefer-b' %}You preferred {{ label_b }} (B) over {{ label_a }} (A).{% else %}Tie: {{ label_a }} (A) and {{ label_b }} (B) stand equal.{% endif %} Recorded as {{ comparator_class }}{% if wanted_classes %} — the pair wants its {{ wanted_classes|join(' and ') }} judgment too: flip the toggle and judge again{% endif %}.</span>
  </sl-alert>
</sl-animation>
```
The teaching's copy per the scope: "recorded as [class] — the pair wants its [other-class] judgment too: flip the toggle and judge again". The acknowledged echo, the undo arm, the chain/deliberate/fetch arms UNCHANGED (the standing bytes). The ack AND the pair fragment each append the OOB state regions (HTMX's hx-swap-oob — the response's out-of-band swaps):
```html
<div id="state-home" hx-swap-oob="true">{% include "state-home.html" %}</div>
<sl-progress-bar id="journey-meter" hx-swap-oob="true" value="{{ meter_value }}" label="pairs judged">{{ judged }} of {{ total }} pairs judged</sl-progress-bar>
```
(3f) THE DRAWER — THE SITTING'S STATE HOME (web/templates/sitting.html + the new web/templates/state-home.html): sitting.html's header line becomes the identity's face + the state's open control:
```html
{% if remembered_name %}
<p class="quiet"><sl-avatar initials="{{ remembered_name[:2].upper() }}" label="the avatar of {{ remembered_name }}" style="--size: 1.5rem;"></sl-avatar> voting as: {{ remembered_name }}</p>
{% endif %}
<sl-button class="state-open" size="small">the sitting's state</sl-button>
<sl-drawer label="The sitting's state" class="state-drawer">
  <div id="state-home">{% include "state-home.html" %}</div>
</sl-drawer>
```
app.js wires the open (the pinned drawer extraction :783 — drawer.show() at the button's click; the default close behavior stands — the docs' own "the default behavior is the best behavior"). THE DRAWER'S CONTENTS (state-home.html — the summary the scope ruled): the pair's live corroboration state (the human check / the llm check over pair_classes: each class a line, check2-circle when count >= 1 else circle, "judged"/"waiting" — the icons per the alert extraction's own vocabulary), the pairs judged/total, the quorum, the run id, the share URL — the quorum/run id/share URL the manifest + request's own data. The unremember arm + the corroboration teaching line (:15) UNCHANGED.
(3g) THE PROGRESS-BAR — THE JOURNEY METER (sitting.html, above the pair include): `<sl-progress-bar id="journey-meter" value="{{ meter_value }}" label="pairs judged">{{ judged }} of {{ total }} pairs judged</sl-progress-bar>` (the pinned progress-bar extraction :1004/:1016 — value 0-100, the label for assistive devices, the default slot the inside-indicator label). Judged-of-total, live via the OOB regions at every serve + ack.
(3h) THE FLOW ADVANCING ONCE CORROBORATED: no new machinery — the walk's standing law (session.py:334-337) advances the serve the moment both classes stand; the toggle makes the llm leg castable at the browser; the fetch arm (vote-ack.html's else arm) re-serves the same pair while wanting, the next pair once corroborated. FR-UX-0006's entry stands as the record: its cure IS the advance.

§4 FR-UX-0003 — THE PROBE'S ONE-LINER (the file: Makefile :35)
The start probe's read-back line gains the switch teach, the scope's token carried verbatim — the line's parenthetical ends: `...000 = still booting: make status; AUTH=off -> make start AUTH=off)`. The full line (the only change the trailing clause, appended after "make status"):
`...401 = answering-and-armed (AUTH=on); 404 = answering but the gate is not armed,404 = answering); 000 = still booting: make status; AUTH=off -> make start AUTH=off)\n'`
The stop+restart discipline (FR-UX-0003's own workaround) implied by the command form; the Makefile's AUTH default (:7) untouched.

§5 FR-UX-0007 — THE DESCRIPTION LANE (the additive optional third element; the files: src/prioritree/registry.py, src/prioritree/service.py, src/prioritree/run_store.py, web.py, landing.html, pair.html)
THE DATA SHAPE — [id, label, description?] down the whole chain, the two-element pairs byte-identical back-compat:
- registry.py: ItemRow gains `description: str = ""` (the additive default last — every standing construction back-compat by construction); _coerce_rows returns (id, label, description) triples, accepting ItemRow (its description carried) or a 2-length or 3-length sequence (the third must be a string, else the shape refusal; 2-length => description ""); the shape refusal's expected text becomes "rows of (string id, string label[, string description])"; register_run's freeze carries the description into the frozen rows. The cardinality/duplicate/declaration/quorum refusals byte-unchanged.
- service.py: RegisterRunRequest.items becomes `list[tuple[str, str] | tuple[str, str, str]]` (the two-element form validates identically — the union's first arm); the manifest route's ITEMS becomes `[[row.id, row.label] + ([row.description] if row.description else []) for row in manifest.items]` — THE THIRD ELEMENT ONLY WHEN NON-EMPTY (the two-element wire byte-identical).
- run_store.py: the manifest line's items the same conditional form (:676); _require_items_field accepts 2- or 3-length arrays of strings (the third the optional description, default ""), returning triples for the reconstruction; the refusal text "items[{slot}] a 2- or 3-length JSON array of strings (the third the optional description)". THE ROUND-TRIP: a description-carrying manifest loads to the door's manifest with the descriptions carried; a two-element manifest loads + re-registers byte-identically (the standing round-trip property extended, never broken).
- session.py's register_run: UNTOUCHED (the Sequence[Sequence[str] | ItemRow] signature already admits the triples).
THE CLI/MCP UNCHANGED — the explicit pairs standing (the additive law; their runs simply carry no descriptions; cli.py + mcp_server.py never edited this cycle).
THE REGISTER FORM: each row's optional description input — `<sl-textarea name="item-description" label="Supporting information (optional)" rows="2" resize="vertical"></sl-textarea>` (the textarea ruled over the input: prose wants room; the form-controls family per the pinned docs).
THE JUDGE CARD: pair.html's each option carries its description BEHIND A SHOELACE DETAILS EXPANDER when present (the pinned details extraction :306 — the summary attribute + the default slot), under each cast-card button:
```html
{% if description_a %}<sl-details summary="more about {{ label_a }}">{{ description_a }}</sl-details>{% endif %}
```
(and the B twin) — the summary the label, the content the description, present only when the manifest carries one. The web's contexts gain description_a/description_b via a _descriptions helper reading the manifest body's rows' third element (`{str(row[0]): str(row[2]) for row in manifest["items"] if len(row) > 2}`) at every serve that renders the pair.

§6 THE SHOELACE FORM AT THE TOUCHED PAGES (the touched pages: the landing + the sitting surface [sitting/pair/vote-ack]; base.html the chrome)
THE LOADER RULED — THE AUTOLOADER KEPT (base.html:9 UNTOUCHED, pinned 2.20.1 already standing): the leaner form priced — the autoloader is ONE script tag at the chrome loading each component on demand (the same per-component CDN fetches a cherry-pick list would name explicitly); cherry-picking's price = 8-10 explicit script tags per page + a per-page maintenance list whose miss silently breaks a component + fatter authored templates; the autoloader's price = its own module + a discovery scan, paid once per page. The pinned docs' own Importing sections defer to it ("If you're using the autoloader or the traditional loader, you can ignore this section" — every component's extraction). THE RULING: keep the standing autoloader; base.html carries zero new bytes; NO build step, NO npm — the free-tier law (jsDelivr's free CDN alone).
THE EIGHT COMPONENTS' EXACT USAGES (citing the pinned extraction per component):
1. AVATAR — the identity's face at the sitting header (initials="{{ remembered_name[:2].upper() }}", label required per the docs: "You should always provide a label for assistive devices", --size 1.5rem) + at the toggle (the icon slot's person/cpu face, --size 2rem).
2. FORM CONTROLS — the register form whole: sl-input (label/required/minlength/help-text; type="number" min="1" the quorum), sl-textarea (the description lane), sl-button type="submit" variant="primary" (the submit; ack.html's own standing form), the setCustomValidity edge + the data-user-invalid styling per the docs' Custom Error Messages + Inline Form Validation sections.
3. ALERT — the ack lane: variant="success" open (open REQUIRED: "Alerts will not be visible if the open attribute is not present"), the icon slot's check2-circle, the teaching inline — never a toast (the acknowledgment must persist at the region).
4. ANIMATION — SPARING, the signal never decoration, TWO placements alone: the ack's acceptance pulse (heartBeat, duration 1000, iterations 1, play — wrapping the alert) + the pair-swap entrance (pair.html's #pair-region wrapping its form in `<sl-animation name="fadeIn" duration="300" iterations="1" play>` — the Animate.css preset set the docs name their base; each fragment swap replays it, the advance felt).
5. DETAILS — the description expander at the judge card (§5), the summary attribute + the default slot per the docs.
6. ICON — the instant-language layer: person/cpu (the toggle's faces), check2-circle/circle (the drawer's checks), check2-circle (the alert's icon) — all Bootstrap Icons default-library names, the label attribute on every non-decorative icon per the docs.
7. DRAWER — the sitting's state home (§3f): label="The sitting's state" (the label required for accessibility per the docs), the default placement (end), show() wired at app.js, the default close behavior (the docs' own ruling), NO contained/modal overrides.
8. PROGRESS-BAR — the journey meter (§3g): value 0-100, the label attribute for assistive devices, the default slot "judged of total" inside the indicator.
HTMX + Web COMPONENTS STANDING: HTMX 2.0.7 (base.html:10), the hx-swap-oob regions (§3e), the pt-copy Web Component untouched; app.js the Web Components + wiring home.

§7 THE ARCS (the suite's new tests, the count priced: EIGHTEEN new test functions across five files)
AT tests/test_web_face.py (+11): (1) test_mint_slug_law — the parametrized slug cases (lowercase/dash/trim); (2) test_mint_dedupe_suffixes — craft/craft-2/craft-3 + the coffee/coffee-2 collision; (3) test_register_refuses_the_empty_slug_inline — the family grammar at 200, the service never called; (4) test_register_mints_ids_posts_label_pairs — the wire's [id,label] pairs asserted (the service contract unchanged); (5) test_register_writes_the_remember_cookie — the 201 sets the session, the cookie in the jar; (6) test_register_carried_identity_no_second_ask — the sitting after the register renders no comparator ask; (7) test_pair_carries_the_class_toggle_human_default — the hidden field + the avatar's person face at the fresh session; (8) test_vote_remembers_the_last_class — the llm cast persists the class, the next serve's toggle pre-stamped llm; (9) test_llm_cast_corroborates_and_advances — THE CURE END-TO-END: the human cast re-serves the same pair (uncorroborated), the flip + the llm cast advances to the next pair; (10) test_drawer_state_home_renders — the checks (check2-circle/circle), judged-of-total, quorum, run id, share URL; (11) test_ack_teaches_the_missing_class — the alert's copy + the OOB state-home + the OOB meter carried.
AT tests/test_run_store.py (+2): (12) test_three_element_manifest_loads_descriptions_carried — the loader's both-forms law, the door's manifest carrying the descriptions; (13) test_manifest_items_third_element_only_when_present — the write's conditional form, the two-element rows byte-identical.
AT tests/test_registry.py (+1): (14) test_pairs_and_triples_both_coerce — the door accepts [id,label] + [id,label,desc]; ItemRow.description's default "".
AT tests/test_session.py (+2): (15) test_corroboration_state_counted_set_only — the superseded vote's class never corroborates; judged only at quorum AND corroborated; (16) test_corroboration_state_empty_run_zero_of_total — the fresh run: judged 0, total C(n,2), every class 0.
AT tests/test_service_face.py (+2): (17) test_corroboration_route_body_state_scope — the 200 body's shape, the state-scope door passing the web's key; (18) test_corroboration_route_unknown_run_404.

§8 THE FLOOR'S COUNT + THE FENCE'S MOVE (the four surfaces at the new count)
THE FOUR PRINCIPAL SURFACES' NEW COUNTS (static, the run's count verified at jikko's floor-green step — the gate's own condition "the suite at the moved count verbatim"): test_web_face.py 78 -> 89; test_run_store.py 12 -> 14; test_registry.py 12 -> 13; test_session.py 14 -> 16 — plus the fifth touch priced: test_service_face.py +2 (the corroboration route's wire). THE SUITE GROWS BY 18. THE FENCE'S MOVE (the moved existing arcs, named): (a) test_web_face's register arcs (test_register_fragment_ack, test_register_fragment_share_at_quorum_2, test_register_refusal_inline_at_200, test_register_refusal_bad_quorum, test_csrf_valid_token_passes_register_and_vote) re-based to the label-only form (the item-id posts gone); (b) the pair-region arcs asserting #pair-region's inner bytes move to the sl-animation-wrapped form; (c) test_service_auth's route-walk fences (test_no_key_refused_401_at_every_route, test_fence_route_table_walk_every_service_route_gated) gain the corroboration route's parameterization (the door-token count UNCHANGED — the state door reused, six doors seven routes); (d) the description lane's additive union breaks NO standing arc (the two-element forms still pass everywhere — the back-compat law held at the fence).

§9 THE PIECE MAP (seam-sized pieces in order; each piece one jikko dispatch, the bytes authored per piece)
1. THE DESCRIPTION LANE AT THE DOOR — registry.py: ItemRow.description + _coerce_rows' triples + the freeze + the shape text. [test_registry +1]
2. THE DESCRIPTION LANE AT THE STORE — run_store.py: the manifest line's conditional third element + _require_items_field's both-forms law.
3. THE DESCRIPTION LANE AT THE WIRE — service.py: RegisterRunRequest.items' union + the manifest route's conditional ITEMS. [test_run_store +2]
4. THE CORROBORATION COMPUTATION — session.py: CorroborationState + corroboration_state (the counted rollup, judged/total over the full queue). [test_session +2]
5. THE CORROBORATION VERBS — run_store.py + service_store.py: the Persist + seam read verbs (the census shape).
6. THE CORROBORATION ROUTE — service.py: the path constant + the GET route (the state door) + _ROUTE_TABLE's line. [test_service_face +2]
7. THE MINT + THE IDENTITY + THE CLASS CARRY — web.py: _slug + _mint_ids + the register route's rework (label rows, the empty-slug refusal, _remember at 201) + _SESSION_CLASS + the three serve contexts' comparator_class + the vote route's class remember + the _corroboration consults/contexts (the helper, wanted_classes, meter_value, sitting_url) + _descriptions.
8. THE LANDING FORM — landing.html + app.js + app.css: the Shoelace register form (label + description rows, the live mint preview, the setCustomValidity edge, the data-user-invalid styling).
9. THE JUDGE CARD — pair.html + app.js + app.css: the class toggle (the avatar's face + the flip) + the hidden field + the details expanders + the pair-swap entrance (sl-animation fadeIn) + the descriptions' contexts.
10. THE SITTING CHROME — sitting.html + state-home.html + app.js: the header avatar + the drawer + the open wiring + the progress-bar + the state-home template (the checks, judged/total, quorum, run id, share URL) + the degrade grammar.
11. THE ACK'S DANCE — vote-ack.html: the sl-alert teaching + the heartBeat pulse + the OOB state regions.
12. THE PROBE'S ONE-LINER — Makefile: the read-back's AUTH=off clause.
13. THE ARCS — the five test files' eighteen arcs + the fence's moved arcs (the register re-base, the pair-region wrapper, the route-walk fences).

§10 THE BOUNDS (the fence the build carries)
- THE ADDITIVE LAW: every standing contract byte-unchanged — the register wire's [id,label] pairs still legal (the third element ADDITIVE); the /next + cast-ack bodies untouched; the new corroboration route additive; the CLI/MCP surfaces untouched; the serve walk untouched; the standing routes' shapes untouched.
- THE BACK-COMPAT BYTE-IDENTICAL: the two-element manifests load + round-trip byte-identically; the two-element wire renders byte-identically at the manifest route; a pre-cycle run file loads clean (the loader's both-forms law).
- THE ZERO-IGNORE BAR: ruff zero findings, pyright 0 errors 0 warnings 0 informations — no ignore is ever a convenience; a lint or type ignore is a ruling, and this cycle rules none.
- NO WEB AWESOME EVER: Shoelace the universe permanent (the ruling's own words); the sunset notice dead; any piece proposing a successor, migration, or sunset rider is out of grammar.
- THE FREE-TIER LAW: jsDelivr's free CDN alone (Shoelace 2.20.1, HTMX 2.0.7), no build step, no npm, no paid service anywhere in the form.
- THE VERSION UNTOUCHED: pyproject's version + the algorithm stamps (TALLY_ALGORITHM, coverage_form) byte-unchanged; this cycle is UX, never a release.
- THE STANDING LAWS CARRIED: five-field docstrings (Purpose/Refuses when/Re-run/Touches/Provenance) on every new public symbol; the naming law (a new symbol's name the first word of its act-statement); content-in-configuration (the path constants, the route table, the session keys); no asserts, no prints; the family grammar (expected/found/next_action) at every refusal; the no-anchoring law held (the census counts still never rendered); the templates authored files (never hand-edit cycle-generated surfaces — none are); the patch the one mutation verb, findings fixed in the same turn.

THE OPEN QUESTIONS NAMED (never decided by this seat): (1) the duplicate-label case's form — the suffix + the live preview ruled here, the blocking alternative named as the trade-off; (2) the policy-keyed runs' meter residual — the full-queue universe ruled, the walk-universe meter an earned act when the policy flow reaches the web; (3) the drawer's placement (end) + the alert's variant (success) — the craft's choices within the fit-map's rulings, the collaborator's walk the verdict.
