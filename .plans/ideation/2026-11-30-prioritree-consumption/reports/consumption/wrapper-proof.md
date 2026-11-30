<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — consumption/wrapper-proof

**Route:** prioritree-consumption (composed) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-30T18:57:25Z |
| 2 | report | keisan | 2026-11-30T18:57:54Z |
## Reported by keisan — 2026-11-30T18:57:54Z

WRAPPER-PROOF — the two probes fired through the calculate tool (the wrapper channel, not the battery), one primary act, one sitting.

SITTING CONTEXT: fresh session — the restart conducted; the wrapper bound at start in the module form `uv run python -m kepric_calculate`, serving the INSTALLED kepric-calculate 0.2.0 from the venv.

PROBE 1 — THE DOOR (calculate binom-test, k="0", n="10001", p="0.5", sided="one").
EXPECT: the REFUSED block (the ThreePart form carrying "compute-cost ceiling", "log-combination", "normal-cdf"); never a computed value, never a traceback, never "No module named kepric_calculate".
RESPONSE VERBATIM (rode the tool's stderr channel):
REFUSED
Expected: a computable exact-int binomial tail (n within the compute-cost ceiling: n <= 10000)
Found: n='10001' — the exact-int tail walk prices n+1 terms (each a comb up to ~0.3*n digits), past the compute-cost ceiling
Next-action: pass the smaller n, or price the terms in log space (log-combination + log), or the normal approximation (normal-cdf)
VERDICT: MATCH — the ThreePart REFUSED form returned, all three required strings present ("compute-cost ceiling" in Expected and Found; "log-combination" and "normal-cdf" in Next-action); no computed value, no traceback, no "No module named kepric_calculate". The 0.2.0 pre-gate held the door, refusing n=10001 past the n <= 10000 compute-cost ceiling before any exact-int tail walk.

PROBE 2 — THE TRACE LINE (calculate add, a="2", b="3").
EXPECT: the trace line {"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}.
RESPONSE VERBATIM (rode the tool's stdout channel):
{"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}
VERDICT: MATCH — the exact trace line returned byte-for-byte: op add, args {"a": "2", "b": "3"}, result 5. The provenance inseparable from the number.

SUMMARY: 2/2 MATCH, 0 findings, nothing papered. The wrapper channel is proven: the module form (`uv run python -m kepric_calculate`) serving the installed kepric-calculate 0.2.0 both refuses doctrine-shaped past the compute-cost ceiling and emits the trace line in the provenance-inseparable form.
