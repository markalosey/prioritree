<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — validate/version-pin

**Route:** prioritree-maintenance (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T23:22:42Z |
| 2 | report | kensho | 2026-11-28T23:25:42Z |
## Reported by kensho — 2026-11-28T23:25:42Z

G-VERSION-PIN — THE KENSHO LEG (packet validate/version-pin, actor kensho, 2026-11-28): the independent verify AT THE TREE's bytes + the independent re-run — never at jikko's report. Every check below read at the tree this session.

(1) THE ARC AT THE BYTES — tests/test_cli.py:279-284, the eleventh arc, present immediately after test_vote_swapped_flag_maps_canonical (:248-276). Body verbatim:

    def test_version_emits_installed_metadata_value(capsys: pytest.CaptureFixture[str]) -> None:
        """--version → SystemExit 0, stdout == the installed metadata's value — importlib.metadata the sole source."""
        with pytest.raises(SystemExit) as info:
            command(["--version"])
        assert info.value.code == 0
        assert capsys.readouterr().out == f"{version('prioritree')}\n"

The exact-byte assertion confirmed at :284 — version('prioritree') interpolated, never a literal. NO skip-guard in the arc (no importorskip / skipif / except-pass; absent metadata fails loud, PackageNotFoundError uncaught). The import first in the stdlib block: :25 "from importlib.metadata import version", before pathlib (:26) and typing (:27).

(2) THE FENCE'S FIVE SURFACES AT THE BYTES:
- tests/test_cli.py:2 — """The command-face unit's tests — the eleven arcs (command-face-brief §5, version-pin-brief §1). — with the taxonomy item at :15-17: "(11) --version — the flag's emission the installed metadata's value, importlib.metadata the sole source, never a literal." and the provenance at :19-21: "Provenance: command-face-brief §5, packet synthesize/command-face, route prioritree-cli, 2026-11-21 session; arc (11) — version-pin-brief §1, packet synthesize/version-pin, route prioritree-maintenance, 2026-11-28 session."
- .github/workflows/ci.yml:26 — "      - name: test — pytest, the 491-suite"
- .github/workflows/publish.yml:18 — "      - name: test — pytest, the 491-suite"
- README.md:61 (the line's tail) — "The quality floor: 491 tests green, pyright clean, ruff clean."
- README.md:342 (the Status paragraph's tail) — "The quality floor: 491 tests green, pyright clean, ruff clean."

(3) THE FLOOR RE-RUN — at kensho's own hands, this session, instrument outputs verbatim:
- pytest (the whole suite): "491 passed in 47.56s"
- ruff: "uv run ruff check src/ tests/" → "All checks passed!" — zero findings.
- pyright: "uv run pyright" → "0 errors, 0 warnings, 0 informations".

(4) THE BOUNDS CHECKED:
- pyproject.toml:3 read: version = "0.1.0" — the version field untouched.
- The four files read at the bytes, each carrying its expected new bytes: the arc + the eleven-arc header at tests/test_cli.py; the 491-suite step names at ci.yml:26 and publish.yml:18; the 491-green claims at README.md:61 and :342.
- Zero-ignore grep over the four files (test_cli.py: "#\s*(type:\s*ignore|pyright:\s*ignore|noqa|pylint|ruff:)"; the workflows: "ignore|noqa|pylint"; README.md: "type:\s*ignore|pyright:\s*ignore|noqa"): NO matches — no ignore comments landed, the zero-ignore bar stands.
- Working-tree enumeration beyond the four files: kensho's instruments carry no shell/git act (the no-shell law), so a diff-vs-HEAD enumeration is not reachable this leg; the bounds verified at every byte the instruments do reach — green. The floor re-run (491/0/0) corroborates no stray breakage.

(5) THE VERDICT: GREEN — every check green, no finding named. The eleventh arc landed exactly per the brief (exact-byte assertion, no skip-guard, importlib.metadata the sole source, import first in the stdlib block); the fence's five surfaces carry the 491; the floor re-ran green at independent hands; pyproject:3 stands 0.1.0; the zero-ignore bar holds. The G-VERSION-PIN evidence's kensho leg closed.
