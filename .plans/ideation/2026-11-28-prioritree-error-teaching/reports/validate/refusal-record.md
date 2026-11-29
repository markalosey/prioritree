<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — validate/refusal-record

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T05:48:07Z |
| 2 | report | kensho | 2026-11-29T05:50:55Z |
## Reported by kensho — 2026-11-29T05:50:55Z

G-REFUSAL-RECORD — THE KENSHO LEG (packet validate/refusal-record, actor kensho, 2026-11-29): the independent verify AT THE TREE's bytes + the independent re-run — never at jikko's report. Every check below read at the tree this session.

(1) THE MODULE AT THE BYTES — src/prioritree/refusal_record.py whole (200 lines), the five-field docstrings throughout:
- The home constant :51, verbatim: `REFUSALS_HOME: Final[Path] = Path(".prioritree/refusals.jsonl")`.
- The env knob :54 `_REFUSALS_HOME_ENV: Final[str] = "PRIORITYTREE_REFUSALS_HOME"` — read ONCE at import: :76-77 `_resolve_home()` (the override if set, else the default), :81 `_resolved_home: Path = _resolve_home()` (the conftest's redirect seam).
- record_refusal :84-130 — the intrinsic five's JSONL line: :115 `"timestamp": datetime.now(UTC).isoformat(timespec="microseconds")` (the tree's recorded_at idiom), :116 `"class": type(refusal).__name__`, :117-119 the three parts (expected/found/next_action), :121 `sort_keys=True`, :122 `+ "\n"`, the write + flush :124-125.
- THE DEADLOCK CURE'S TWO LINES: :56-58 the naming comment ("The record's dedicated lock subdirectory (the zero-magic-value law): a path no Serialize/CLI/MCP composer can ever pass as a home — the re-entrant same-path flock self-deadlock's cure (the lockfile at {parent}/refusals-lock/).") + :59 `_RECORD_LOCK_DIR: Final[str] = "refusals-lock"`; the lock line :123, verbatim: `with Lock(_resolved_home.parent / _RECORD_LOCK_DIR), _resolved_home.open("a") as handle:`.
- THE DEADLOCK'S CURE VERIFIED AT THE CHAIN: store_lock.py read — :33 `_LOCK_FILE_NAME: Final[str] = ".prioritree.lock"`, :80 `self._lock_path = store_home / _LOCK_FILE_NAME`, :88-90 `__enter__` mkdirs the injected home (parents=True, exist_ok=True) then opens the lockfile "a" + fcntl.flock LOCK_EX. So the record's Lock lands its lockfile at `{parent}/refusals-lock/.prioritree.lock` (the default: `.prioritree/refusals-lock/.prioritree.lock` — the dispatch's stated path, derived at the bytes). THE COLLISION WAS REAL: the CLI's key mint composes `with Lock(home.parent)` (cli.py:473, read at the fifth-refusal leg) — the default keys home `.prioritree/keys.jsonl`'s parent is `.prioritree`, its lockfile `.prioritree/.prioritree.lock`; a KeyStoreRefusedError minted inside that held window (the store's mint gates raise inside the CLI's Lock block) would, at a naive `_resolved_home.parent` lock, re-Lock the SAME `.prioritree` → the SAME lockfile inode → flock LOCK_EX re-entry from the same process via a new fd → the self-deadlock. The cure's dedicated `refusals-lock` subdirectory — a path no Serialize/CLI/MCP composer can ever pass as a home (composers pass store homes: the runs store, the keys home's parent, the injected service/mcp homes; `refusals-lock` a lock-artifact directory minted solely here) — makes the lockfile paths unable to collide: the re-entrant same-path flock self-deadlock STRUCTURALLY IMPOSSIBLE at the bytes.
- The narrow degrade: :112 `try:` wraps the whole write INCLUDING the Lock (the Lock inside the try); :126 `except OSError:` + :130 `return` — never `pass`, never a broad Exception (the module's own bugs never hidden); the teaching form never masked.
- The reads: _read_lines :133-159 (the defensive parse — a torn tail line skipped, json.loads ValueError → continue, never the reader's crash); count_by_class :162-181 (the class-name → count, {} on absent/empty); first_repair :184-200 (the FIRST line's next_action — the append order chronological; None on the empty record). No lock at the reads.

(2) THE NINE CALLS + IMPORTS — the grep returns exactly nine `record_refusal(self)` sites + seven imports + the module's own def/__all__ (no tenth). Each call the __init__'s FINAL statement immediately after the super().__init__ mint; each import in its sorted first-party block:
- registry.py: :17 import (the sole first-party line), :118 call after the mint :117.
- votes.py: :39 import (sorted: refusal_record < registry < scheduler), :174 call (VotesRefusedError, after :173) + :208 (SupersedeRefusedError, after :207).
- tally.py: :30 import (sorted: policy < refusal_record < scheduler < votes), :152 call (after :151).
- run_store.py: :38 import (sorted: refusal_record < registry < session < votes), :110 call (after :109).
- key_store.py: :34 import (sorted: refusal_record < votes), :97 call (after :96).
- key_verify.py: :26 import (the sole first-party line), :78 call (KeyVerifyError, after :77) + :117 (KeyScopeError, after :116).
- web.py: :73 import (sorted: key_verify < refusal_record < scheduler < service < votes), :231 call (CsrfRefusedError, after :230).
- session.py ABSENT from the grep — untouched, ExhaustedQueue never records; cli.py ABSENT — untouched by this unit.

(3) THE CONFTEST REDIRECT — tests/conftest.py:24-33: `@pytest.fixture(autouse=True)` `_refusal_record_home(tmp_path, monkeypatch)` — `home = tmp_path / "refusals.jsonl"`; `monkeypatch.setattr("prioritree.refusal_record._resolved_home", home)`; returns home. The docstring cites refusal-record-brief §3 (the suite's assertion sites construct refusals; unpatched, every floor run pollutes the real home). The pre-standing service-first import (:19-21, FR-MEM-0045) rides unchanged.

(4) THE FIVE ARCS — tests/test_refusal_record.py whole (98 lines), the five-field header :2-19 (Purpose / Refuses when / Re-run / Touches / Provenance): the write+oracle arc :33-46 (one construction → exactly one line, `set(entry) == {"timestamp", "class", "expected", "found", "next_action"}` — the intrinsic five ALONE, the oracle law pinned); the degrade arc :49-60 (a blocker file at the parent → the home unwritable; the KeyVerifyError construction still succeeds, `str(refusal).startswith("refused —")` — the teaching form intact); the flock arc :63-82 (Barrier(2), two threads × 25 constructions → `len(lines) == 50`, every line `json.loads` a dict — the concurrent appends never tear); the count arc :85-90 (`count_by_class() == {"RegistryRefusedError": 1, "VotesRefusedError": 2}`); the pointer arc :93-98 (`first_repair()` is None on the empty record, then the earliest line's next_action).

(5) THE FLOOR RE-RUN — at kensho's own hands, SEQUENTIALLY, one instrument per call (the ladder's discipline held), instrument outputs verbatim:
- pytest (the whole suite, first): "507 passed in 42.47s" — the expected count at the suite's known duration, no hang.
- ruff (second): "uv run ruff check src/ tests/" → "All checks passed!" — zero findings.
- pyright (third): "uv run pyright" → "0 errors, 0 warnings, 0 informations".

(6) THE BOUNDS:
- pyproject.toml:3 read: version = "0.1.0" — the version field untouched.
- The fence's four count surfaces at 507: .github/workflows/ci.yml:26 "      - name: test — pytest, the 507-suite"; .github/workflows/publish.yml:18 "      - name: test — pytest, the 507-suite"; README.md:61 "The quality floor: 507 tests green, pyright clean, ruff clean."; README.md:342 (the Status tail) the same clause.
- The two Discipline sites at the bytes: README.md:315 the CWD law — "The stores (`.prioritree/runs`, `.prioritree/keys.jsonl`, `.prioritree/refusals.jsonl`) resolve CWD-relative — run from the repo root, or your data lands where you stood…"; README.md:318 — "**`.prioritree/` mints at runtime** — the server pid and log, the runs store, the keys store, the refusals store; gitignored, never present in a clone."
- Zero-ignore grep over all *.py in the tree: NO matches — no ignore comments landed, the zero-ignore bar stands.
- The unit's byte set (refusal_record.py + the seven class modules' import/constructor lines + tests/conftest.py + tests/test_refusal_record.py + the six README/workflow surfaces) each carrying its expected bytes at the reads; working-tree enumeration beyond them not reachable at kensho's instruments (the no-shell law), stated honestly; the 507/0/0 floor corroborates no stray breakage.

(7) THE VERDICT: GREEN — every check green, no finding named. The module landed whole per its brief (the home constant, the env knob read once, the intrinsic five's line, the narrow degrade); the deadlock's cure verified AT THE CHAIN (the collision real at cli.py:473's Lock(home.parent) == the record home's parent; the dedicated refusals-lock subdirectory making the lockfile collision — and with it the re-entrant same-path flock self-deadlock — structurally impossible); the nine calls each the __init__'s final statement at the seven class modules, session.py and cli.py untouched; the conftest redirect autouse; the five arcs pinned with the five-field header; the floor re-ran green at independent hands (507 passed / ruff zero / pyright 0-0-0, sequentially, no hang); the bounds hold. The G-REFUSAL-RECORD evidence's kensho leg closed.
