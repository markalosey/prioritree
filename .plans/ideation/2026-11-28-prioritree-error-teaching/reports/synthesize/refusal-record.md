<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesize/refusal-record

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T02:40:54Z |
| 2 | report | togo | 2026-11-29T02:46:12Z |
## Reported by togo — 2026-11-29T02:46:12Z

THE REFUSAL-RECORD UNIT'S BUILD BRIEF — togo (統合), packet synthesize/refusal-record, route prioritree-error-teaching, 2026-11-29. The build's single governed artifact — the exact-task spec jikko's dispatch cites. READ-ONLY held; the ground re-read this sitting (the design synthesis §6 — the three laws + the field ruling; the recommendation rank 3) + the tree's bytes (store_lock.py whole; key_store.py's home school :41-48; conftest.py whole; .gitignore whole; README's Discipline :315/:318; the post-idiom sentinel verified at registry.py:103; the timestamp idiom at registry.py:357 + votes.py:679). The brief-gate (G-REFUSAL-RECORD-BRIEF) rules on it.

§0 THE SEQUENCING'S HONEST NOTE: the cure is MID-BUILD at this sitting's bytes (cli.py's docstring already "the five"/"the four" — read; test_cli.py still eleven arcs; the fence at 501). The record fires THIRD per the ruled sequencing — its build AFTER the cure's gate closes green; the fence pairs below assume the COMPLETED sequencing (BEFORE at 502); if the build ever fires out of order, the fence readjusts at the live bytes (the honest-cure law reads the tree, never the memory). The arithmetic: 491 + 10 (idiom) + 1 (cure) + 5 (record) = 507.

§1 THE NEW MODULE — src/prioritree/refusal_record.py (the compound idiom: run_store, key_store, store_lock — the domain first; the FUNCTION carries the naming law's verb: record_refusal). THE CORE SHAPE (the exact bodies; the five-field docstrings at the builder's per the law):

- THE HOME (the KEYS_HOME school verbatim, key_store.py:45): `REFUSALS_HOME: Final[Path] = Path(".prioritree/refusals.jsonl")` — CWD-relative, the module constant; the env override `PRIORITYTREE_REFUSALS_HOME` the knob from birth (the configurability law), read ONCE at import via `_resolve_home()` (key_store's own law :43-44 — "read ONCE at boot, never per-request"; a moving home mid-process is a split record) into the module attribute `_resolved_home` (the conftest's redirect seam).
- THE PROTOCOL (pyright-strict, no shared base needed): `class _Refusal(Protocol): expected: str; found: str; next_action: str` — the structural shape the record reads.
- THE WRITE:
    def record_refusal(refusal: _Refusal) -> None:
        try:
            _line = json.dumps({
                "timestamp": datetime.now(UTC).isoformat(timespec="microseconds"),
                "class": type(refusal).__name__,
                "expected": refusal.expected,
                "found": refusal.found,
                "next_action": refusal.next_action,
            }, sort_keys=True) + "\n"
            with Lock(_resolved_home.parent):
                with _resolved_home.open("a") as _handle:
                    _handle.write(_line)
                    _handle.flush()
        except OSError:
            # The degrade law: swallowed — never raising out of the refusal path,
            # never masking the teaching form (best-effort: at a full-disk moment
            # the refusal renders but does not record).
            return
  THE RULINGS: the TIMESTAMP the tree's recorded_at idiom verbatim (registry.py:357/votes.py:679 — datetime.now(UTC).isoformat(timespec="microseconds")); the LINE the key_store school ("one flat self-describing line... sort_keys deterministic bytes, one complete line + newline + flush per write", key_store.py:6-9); THE CONCURRENCY LAW — the append composes `Lock(_resolved_home.parent)`: store_lock's seam REUSED WHOLE (the context manager, LOCK_EX blocking, the lockfile at `.prioritree/.prioritree.lock` — the machine-wide inode the runtime home's listing already shows standing; the record's appends serialize with every composer at the root lockfile; the inode law inherited — mkdir on demand in Lock's enter, the "a" open never truncated, NEVER deleted, store_lock.py:83-97); THE DEGRADE LAW — the narrow `except OSError: return` around the WHOLE write (every failure surface the disk/permission class; a broad Exception would hide the module's own bugs; the swallow SILENT — stderr is the teaching channel; `return` never `pass` — the S110 class avoided by construction, the zero-ignore bar held, no ruling owed); THE ORACLE LAW — the INTRINSIC FIVE alone (timestamp, class, expected, found, next_action): the target's author, the key identity, the CSRF token NEVER recorded ("a record that un-elides is a protocol violation wearing the protocol's clothes").
- THE READS (the aggregate's dissolved form): `def count_by_class() -> dict[str, int]` (the class-name → count over the lines; absent home/empty file → {}); `def first_repair() -> str | None` (the FIRST line's next_action — the append order chronological, the first line the first event; None when empty). THE READS' DISCIPLINE: no lock at the reads (LOCK_EX the writers' seam; a locked read would block writers for a convenience); the parse DEFENSIVE — a malformed or trailing partial line SKIPPED, never the reader's crash (the append-in-progress window; complete lines stable once flushed); the loads' Any narrowed per the key_store cast school.
- THE IMPORTS: stdlib + `from prioritree.store_lock import Lock` ALONE — no cycle (class modules → refusal_record → store_lock → stdlib; web.py's service cycle untouched).

§2 THE NINE WRITES — the same shape at all nine. THE POSITION ruled once: AFTER the super().__init__ mint — the fields assigned, the message rendered, THEN the record call (the object WHOLE when the event lands; a half-constructed event never logged). THE CALL LINE: `record_refusal(self)` — identical at all nine sites, the final statement of each __init__ body (registry.py after :115; votes.py after :172 and :205; tally.py after :150; run_store.py after :108; key_store.py after :95; key_verify.py after :75 and :113; web.py after :229). THE DEGRADE LAW'S HOME: the try lives in record_refusal, NEVER at the nine call sites — the constructors stay clean one-liners (nine duplicated trys refused; the record module the law's one home). THE IMPORT: `from prioritree.refusal_record import record_refusal` per each of the SEVEN class modules' sorted first-party block (the ruff/isort form enforcing the position). SESSION.PY NOT TOUCHED — ExhaustedQueue never records (the DONE signal out, the N818 law: never a refusal, never recorded as one).

§3 THE CONFTEST REDIRECT — the suite's constructions never touch the real home (the load-bearing guard: the 52 assertion sites construct refusals; unpatched, every floor run pollutes the real .prioritree/refusals.jsonl). The fixture, appended to tests/conftest.py (the conftest's docstring grown to name it — the honest-cure law; the teaching pre-import stands untouched above):

    @pytest.fixture(autouse=True)
    def _refusal_record_home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
        """Redirect the refusal record's home to tmp — the suite's constructions never touch the real home.

        The record unit's load-bearing guard (refusal-record-brief §3): the suite's assertion
        sites construct refusals; unpatched, every floor run pollutes the real home. Returns
        the redirected path — the record's arcs read their lines here.
        """
        home = tmp_path / "refusals.jsonl"
        monkeypatch.setattr("prioritree.refusal_record._resolved_home", home)
        return home

An autouse fixture RETURNING the redirected path — every test's constructions land at its own tmp home; the record's arcs request the fixture by name for the path. (The conftest gains pathlib.Path + pytest imports per its sorted idiom.)

§4 THE ARCS — FIVE (the design's bound; the dispatch's oracle arc folded into the write arc — one read, both assertions), at tests/test_refusal_record.py (NEW, the naming law; the header the tree's test-module convention — the arcs enumerated, the five fields, the provenance citing this packet + the design synthesis §6):
1. THE WRITE+ORACLE ARC: one construction (RegistryRefusedError, keyword per the sentinel) lands EXACTLY ONE line at the redirected home; `set(entry) == {"timestamp", "class", "expected", "found", "next_action"}` (the intrinsic five, NOTHING else); the class/expected/found/next_action fields byte-true; the timestamp present (a non-empty string — never asserted against a wall clock).
2. THE DEGRADE ARC: the home redirected to an unwritable path (a FILE at the parent: `blocker = tmp_path / "blocker"; blocker.write_text("x")` then the home `blocker / "refusals.jsonl"` — the Lock enter's mkdir raises FileExistsError, the OSError subclass) → the construction STILL SUCCEEDS (no raise — the assignment binds; an attribute read asserted); the teaching form intact.
3. THE FLOCK ARC (the concurrence pin, the store_lock precedent's own tested form): a Barrier(2), two threads each constructing 25 refusals after the release → the file holds 50 lines, EVERY line complete and parseable (the flock held per append; the interleave never tears a line).
4. THE COUNT ARC: three constructions across two classes (one RegistryRefusedError, two VotesRefusedError) → `count_by_class() == {"RegistryRefusedError": 1, "VotesRefusedError": 2}`.
5. THE POINTER ARC: `first_repair() is None` on the empty record (asserted FIRST); then two constructions with distinct next_actions → `first_repair()` == the FIRST construction's next_action (the earliest line's own cure).

§5 THE FENCE — the citing surfaces' exact pairs (the BEFORE at the completed sequencing, 502): ci.yml:26 + publish.yml:18 — "the 502-suite" → "the **507**-suite"; README.md:61 + :342 — "502 tests green" → "**507** tests green" (one glyph each; the lines' other numbers untouched); THE DISCIPLINE SECTION'S TWO SITES (read this sitting, both cured per the honest-cure law): README.md:315 — BEFORE: "- **The CWD law.** The stores (`.prioritree/runs`, `.prioritree/keys.jsonl`) resolve CWD-relative — ..." → AFTER: the stores list grown to "(`.prioritree/runs`, `.prioritree/keys.jsonl`, `.prioritree/refusals.jsonl`)" (the line's remainder untouched); README.md:318 — BEFORE: "- **`.prioritree/` mints at runtime** — the server pid and log, the runs store, the keys store; gitignored, never present in a clone." → AFTER: "...the runs store, the keys store, the refusals store; gitignored, never present in a clone." THE FLOOR: 502 + 5 = 507.

§6 THE BOUNDS. TREE-ONLY (the sdist carries no tests — the record's arcs ship nothing; the MODULE ships — the record rides the wheel, the release question's cargo named at the design). THE VERSION UNTOUCHED (pyproject:3 stands 0.1.0; 0.2.0 at the close). ONE PATCH ONE PURPOSE ONE DISPATCH: TWELVE FILES — src/prioritree/refusal_record.py (NEW) + the seven class modules (the import + the one-line call each) + tests/conftest.py + tests/test_refusal_record.py (NEW) + ci.yml + publish.yml + README.md; cli.py and session.py UNTOUCHED; zero src overlap with the cure's set (cli.py + test_cli.py); the fence trio the SHARED standing surfaces (sequential dispatches, each patch at its own count); the parts INSEPARABLE (a call without the module a NameError; a module without the calls dead code; the fixture without the calls a guard for nothing). THE GITIGNORE VERIFIED: `.prioritree/` at :184 — the home never in a clone; no gitignore change owed. THE RETURN FORMS: the patch's files list; the floor at "507 passed" verbatim; the fence's read-backs (the four count surfaces + the two Discipline sites + the new file's header); ruff "All checks passed!" + pyright "0 errors, 0 warnings, 0 informations" verbatim; the five arcs green within the 507; any finding FIXED IN THE SAME TURN. THE GATE: G-REFUSAL-RECORD (deterministic-check) — the 507 floor + ruff zero + pyright 0/0/0 + KENSHO'S INDEPENDENT RE-RUN (the build-add auto-stamp minting this packet + the brief-gate; the precedence law held).

READ-BACK CONFIRMED: store_lock.py whole (the Lock form :83-97 — the mkdir-on-demand enter, the "a" open, LOCK_EX/LOCK_UN, the inode law); key_store.py:41-48 (the KEYS_HOME school, the env knob read once); conftest.py whole (the teaching pre-import — the fixture's landing form ruled above it); .gitignore:184 (`.prioritree/` covered); README:315/:318 (the Discipline clauses' current bytes); registry.py:103-115 (the post-idiom sentinel body verified — the brief's call-position ground); the timestamp idiom at registry.py:357 + votes.py:679; the fence at 501 (the cure mid-build — §0's honest note); the design synthesis §6 (the three laws + the field ruling) + the recommendation rank 3 re-read. The brief-gate's ruling is the collaborator's, never this seat's.

PROVENANCE: reports/synthesize/error-design.md §6; reports/design/recommendation.md rank 3; the tree's bytes read this sitting (store_lock.py, key_store.py's home region, conftest.py, .gitignore, README's Discipline section, registry.py's constructor, the fence surfaces). No file touched; this packet report the store's only write. The brief compact returned to the dispatching surface.
