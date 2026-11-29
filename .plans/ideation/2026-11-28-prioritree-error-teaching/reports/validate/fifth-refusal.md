<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — validate/fifth-refusal

**Route:** prioritree-error-teaching (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T02:35:35Z |
| 2 | report | kensho | 2026-11-29T02:39:47Z |
## Reported by kensho — 2026-11-29T02:39:47Z

G-FIFTH-REFUSAL — THE KENSHO LEG (packet validate/fifth-refusal, actor kensho, 2026-11-29): the independent verify AT THE TREE's bytes + the independent re-run — never at jikko's report; the approved brief (reports/synthesize/fifth-refusal.md) read at the tree as the spec the bytes are judged against. Every check below read at the tree this session.

(1) THE CURE AT THE BYTES — cli.py (546 lines, read whole):
- THE IMPORT :43, verbatim: `from prioritree.votes import PRESENTATION_CANONICAL, SupersedeRefusedError, VotesRefusedError` — SupersedeRefusedError in the votes import (the existing line grown, never a new one), sorted within the parens (P < S < V at the ASCII order) — byte-match of the brief §1's AFTER.
- THE EXCEPT TUPLE :534-540, quoted whole (the multi-line paren wrap):
    except (
        StoreRefusedError,
        VotesRefusedError,
        TallyRefusedError,
        KeyStoreRefusedError,
        SupersedeRefusedError,
    ) as refusal:
  FIVE names, SupersedeRefusedError APPENDED LAST — the order the brief §1 rules (the historical-growth idiom, each widening appended; an alphabetical re-sort refused as zero-earn churn). The clause's body untouched (:541-542).
- THE FIVE DOCSTRING SITES, each against the brief §2's AFTER:
  (a) :12 — "message on stdout), 1 the refusal lineage (the five typed refusals, str(e)" — byte-match of §2(a)'s AFTER (the count clause four→five).
  (b) :14-18 — the retired exit-2 sentence's FIVE-DOOR replacement, verbatim: "The door's FIFTH typed refusal — SupersedeRefusedError, the supersedes author mismatch — rides the same tuple clause at 1 (the five-family catch; the service maps it 403, the mcp door PermissionDenied — every tier teaching, never the crash channel)." — the exit-2 claim DEAD at the bytes (the module docstring read whole :1-26: the pre-cure "rides this tier's exit-2 unexpected lane" sentence gone, retired never left stale); the replacement byte-matches §2(b)'s five-door truth.
  (c) :20 — "OperatorDeclaration, the four refusals, ExhaustedQueue, KEYS_HOME, KeyStore," — THE FIRST CATCH, adjudicated GREEN against the spec: the brief §2(c) rules this clause BEFORE "the three refusals" → AFTER "the four refusals" (the run-store/votes/tally refusal trio grown by the fifth's import; the line's earlier naming of StoreRefusedError ruled redundant-as-is — the COUNT is the cure). The landed bytes byte-match the spec's own AFTER — the clause is the approved cured form, never a stale site.
  (d) :494-496 — the command() docstring's enumeration grown, verbatim: "(2) the typed refusals (StoreRefusedError, VotesRefusedError, / TallyRefusedError, KeyStoreRefusedError, SupersedeRefusedError) in ONE / tuple clause BY TYPE →" — THE SECOND CATCH, byte-match of §2(d)'s AFTER (the four-name list grown to five).
  (e) :512-514 — the provenance's grown clause, verbatim: "; the fifth's catch — fifth-refusal-brief §1, packet synthesize/fifth-refusal, route prioritree-error-teaching, 2026-11-29 session." — byte-match of §2(e)'s clause (the version-pin precedent's form).
  The brief §0's TWO FURTHER STALE SITES (beyond the dispatch's named two) — both cured at the bytes: :20 and :494-496 — the honest-cure law held at EVERY site.

(2) THE DEATH PIN AT THE BYTES — tests/test_cli.py's test_supersede_refusal_renders_teaching_form (:294-315), byte-identical to the brief §3's exact body, every line: the construction — _register(tmp_path, _ITEMS_ABC), _cast(tmp_path, "a", "b", _PREFER_A) (comparator-1's human vote, VOTE-0001, its == 0 asserted), then the foreign cast: vote RUN-0001 a b prefer-a _COMPARATOR_ID_FOREIGN human --supersedes _VOTE_ONE --home tmp_path (comparator-2 citing comparator-1's vote — the author mismatch, the fifth raised at the door); the assertions — assert command(argv) == 1 (the mapping's proof: BEFORE the cure this arc reads 2 + traceback; AFTER, 1 + the form — the fall-through's DEATH PIN), err.startswith("refused —") (the three-part prefix), "own vote" in err (the distinctive field); the single-use "--supersedes" inline per the file's convention. The constant :44: `_COMPARATOR_ID_FOREIGN = "comparator-2"` (after _COMPARATOR_ID :43). THE HEADER'S TWELVE-ARC FORM (:2-4) — the restructured wrap, verbatim: :2 `"""The command-face unit's tests — the twelve arcs.` (the summary ends at "arcs.") / :4 `(command-face-brief §5, version-pin-brief §1, fifth-refusal-brief §3.)` (the citations their own parenthetical paragraph). THE DEVIATION JUDGED HONEST: jikko reported it whole; every word of the brief §4.5's single-line AFTER form is present, re-flowed; the single-line form would run ~118 chars — an E501 violation the restructure cures STRUCTURALLY (D205 held: the blank line :3 between summary and body; D400 held: "arcs." ends at a period) — and the proof is mechanical: ruff "All checks passed!" + the zero-ignore grep EMPTY (no noqa/type-ignore anywhere — the cascade cured structurally, never silenced). The taxonomy item (12) :19-21 byte-matches the brief's 5a ("(12) the supersede refusal — the foreign correction caught at 1, the three-part form on stderr (the fifth family in the tuple clause — the fall-through's death pin)."); the provenance :23-27 byte-matches 5b ("arc (12) — fifth-refusal-brief §3, packet synthesize/fifth-refusal, route prioritree-error-teaching, 2026-11-29 session."); the S101/PLR2004 sentence stays the closer (:28).

(3) THE FALL-THROUGH'S DEATH AT THE BYTES — command()'s except chain whole (:531-545), verbatim:
    except ExhaustedQueue as done:
        _report(str(done))
        return EXIT_OK
    except (
        StoreRefusedError,
        VotesRefusedError,
        TallyRefusedError,
        KeyStoreRefusedError,
        SupersedeRefusedError,
    ) as refusal:
        _report_error(str(refusal))
        return EXIT_REFUSED
    except Exception:
        traceback.print_exc()
        return EXIT_UNEXPECTED
  The five-name tuple clause BEFORE the except Exception clause — the order proves the catch (SupersedeRefusedError, an Exception subclass, matched at the tuple, never reaching the fall-through); the fall-through NARROWED (its traffic minus the fifth), never removed — the brief §1's own ruling held at the bytes.

(4) THE FLOOR RE-RUN — at kensho's own hands, this session, instrument outputs verbatim:
- pytest (the whole suite): "502 passed in 43.57s" — the death pin green within the 502 (the arc passing IS the cure's proof; the arithmetic 501 + 1 = 502, the design's bound).
- ruff: "uv run ruff check src/ tests/" → "All checks passed!" — zero findings.
- pyright: "uv run pyright" → "0 errors, 0 warnings, 0 informations".

(5) THE BOUNDS:
- pyproject.toml:3 read: version = "0.1.0" — the version field untouched (0.2.0 the close's act, never this unit's).
- The fence's four surfaces at the bytes, the 502 forms: .github/workflows/ci.yml:26 "      - name: test — pytest, the 502-suite"; .github/workflows/publish.yml:18 "      - name: test — pytest, the 502-suite"; README.md:61 "The quality floor: 502 tests green, pyright clean, ruff clean."; README.md:342 the same clause at the Status tail (ONE GLYPH — the line's other numbers, the dates and cell counts, untouched, read and confirmed).
- The zero-ignore grep over all *.py in the tree: NO matches — every cure structural, jikko's claim true at the bytes.
- The five-file patch (cli.py, tests/test_cli.py, ci.yml, publish.yml, README.md) each carrying its expected new bytes at the reads; working-tree enumeration beyond the five files not reachable at kensho's instruments (the no-shell law — no shell/git act), stated honestly; the 502/0/0 floor corroborates no stray breakage.

(6) THE VERDICT: GREEN — every check green, the deviation judged HONEST (reported whole, every word present, the ruff-clean shape structural and proven by the empty ignore grep), no finding named. The tuple grown to five with the fifth appended last; the import grown sorted; the five docstring sites cured per the brief's own AFTER forms (including the two further stale sites the brief caught beyond the dispatch's named two); the death pin landed byte-exact and green; the fall-through narrowed never removed; the floor re-ran green at independent hands; the bounds hold. The G-FIFTH-REFUSAL evidence's kensho leg closed.
