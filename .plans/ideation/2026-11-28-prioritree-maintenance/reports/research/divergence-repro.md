<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — research/divergence-repro

**Route:** prioritree-maintenance (executing) | **Events:** 3 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T21:17:35Z |
| 2 | report | moho | 2026-11-28T21:28:49Z |
| 3 | report | moho | 2026-11-28T22:10:33Z |
## Reported by moho — 2026-11-28T21:28:49Z

THE REPRO AT THE LIVE LANE — PHASE 1 (THE BEFORE) — moho (盲歩), packet research/divergence-repro, route prioritree-maintenance, 2026-11-28

THE LANE WALKED: the MCP tools lane — the CONNECTED prioritree server serving this session's tools (prioritree_runs_next / prioritree_votes_cast / prioritree_votes_census), AS IT STANDS (built whenever it was built; nothing restarted this phase, per the dispatch — the restart rides the coordinator's lifecycle channel between the phases). A fresh stdio spawn not needed: the connected server IS the before datum.

THE RUN + THE PAIR (identified once at the lane the pack reaches): RUN-0011 served first per the dispatch's naming — the live lane answered done:true (all 3 pairs at quorum k=1 AND corroborated; verbatim envelope below). Fallen to RUN-0009 (live at .prioritree/runs/RUN-0009.jsonl, registered 2026-11-27T19:40:49Z, items river/meadow/willow, quorum 1): its open pair served as [meadow (a), river (b)], canonical order, count 2 at serve — open because UNCORROBORATED (the pair's two records llm-class only, VOTE-0002 superseding VOTE-0001; no human leg).

THE VOTE CAST (one vote, then the byte-identical re-send): winner prefer-b — the river outweighs the meadow at the walk's own gate (the blind walk's honest judgment, corroborating the sitting's lived correction); comparator_id "asi1", comparator_class "llm", notes "phase-1 repro vote (packet research/divergence-repro): the river outweighs the meadow at the walk's own gate — the blind walk's corroboration", presentation_order canonical (the served order).

THE ACKS, VERBATIM (whole envelopes, unparaphrased):
- runs.next RUN-0011: {"done":true,"item_a":"","item_b":"","count":0,"presentation_order":"","expected":"all 3 scheduled pairs at quorum k=1 AND corroborated (>=1 human AND >=1 llm per pair)","found":"the queue is exhausted — the walk fell through with no under-quorum or uncorroborated pair (every pair at quorum on the census's AS-IS counts AND corroborated on the counted votes' per-class rollup)","next_action":"call tally_rank(run_id) — the tally path (R12's DONE; a standing correction can still SAFE HALT it — the census-vs-weighted seam, named and carried)"}
- runs.next RUN-0009 (the serve): {"done":false,"item_a":"meadow","item_b":"river","count":2,"presentation_order":"canonical","expected":"","found":"","next_action":""}
- THE FIRST CAST's ack: {"vote_id":"VOTE-0003","count":3,"acknowledged":false}
- THE RE-SEND's ack (byte-identical — same run_id, pair, winner, comparator_id, comparator_class, notes, presentation_order): {"vote_id":"VOTE-0003","count":3,"acknowledged":false}
- THE CENSUS (the read-back's ledger leg): {"total":3,"items":{"river":3,"meadow":3,"willow":0}}

THE DEDUP'S OWN PROOF, READ AT THE LIVE LANE: the re-send's ack carries the ORIGINAL vote's handle — VOTE-0003, the same handle the first cast's ack returned — with the count UNCHANGED at 3 (serve count 2 → 3 at the original cast → 3 at the re-send; the census's total 3 records — VOTE-0001 superseded, VOTE-0002, VOTE-0003 — no fourth record minted; one voice, never double-counted). THE DEDUP ENGAGED at the connected server.

THE PHASE-1 DATUM, STATED PLAINLY: the live lane reads acknowledged: FALSE on a dedup-proven re-send. The class reproduces at the connected server as it stands: the dedup's mechanics work (the original handle + the unchanged count prove it), but the ack's acknowledged field reads false — while the tree's current bytes thread acknowledged=true at every layer (the threaded contract: "A byte-identical re-send acks the original (acknowledged=true, the count unchanged -- one voice, never double-counted)"). Noted verbatim: the FIRST cast's ack read acknowledged:false as well — the field reads false at this build on both the fresh-record and the dedup paths; the before/after at the restart is the diagnosis's datum.

READ-BACK CONFIRMED: both ack envelopes re-read and quoted verbatim above, no paraphrase; handle and count compared at the read-back (VOTE-0003 = VOTE-0003; 3 = 3; census total 3).

SURFACE NOTE (the unaided walk's adjacent finding, outside the datum): every run file's internal run_id field reads "RUN-0001" (the manifests and votes of RUN-0009/0010/0011 all carry run_id RUN-0001) while the live lane resolves the FILE-NAME ids (RUN-0011 and RUN-0009 both served) — the file-name-vs-internal-id seam observed, reported as found, not diagnosed here.

STATE FOR PHASE 2: the pair [meadow, river] of RUN-0009 remains OPEN (still uncorroborated — llm-class records only: moho's VOTE-0002 + this seat's VOTE-0003; no human leg; quorum k=1); the same byte-identical re-send can re-fire at the restarted server. Nothing restarted by this seat this phase; the session stops here per the dispatch.
## Reported by moho — 2026-11-28T22:10:33Z

THE REPRO AT THE LIVE LANE — PHASE 2 (THE AFTER) — moho (盲歩), packet research/divergence-repro, route prioritree-maintenance, 2026-11-28

THE LANE WALKED: the MCP tools lane — the CONNECTED prioritree server REBOUND at the tree's current bytes (the opencode restart landed at the collaborator's hand before this phase; nothing restarted by this seat — the restart the coordinator's lifecycle act, this phase the measurement only).

THE PRIMARY ACT: the byte-identical re-send re-fired at the reborn lane — same run (RUN-0009), same pair ([meadow, river]), the same vote bytes as phase 1 (winner prefer-b, comparator_id "asi1", comparator_class "llm", notes "phase-1 repro vote (packet research/divergence-repro): the river outweighs the meadow at the walk's own gate — the blind walk's corroboration", canonical presentation). The re-send matched VOTE-0003's payload byte-for-byte.

THE AFTER-ACK, VERBATIM (whole envelope, unparaphrased): {"vote_id":"VOTE-0003","count":3,"acknowledged":true}

THE CENSUS, VERBATIM (the read-back's ledger leg): {"total":3,"items":{"river":3,"meadow":3,"willow":0}} — total 3 records, IDENTICAL to phase 1's census; no fourth voice minted at either phase's re-send. The dedup's proof at this phase: the ORIGINAL vote's handle VOTE-0003 carried back + the count UNCHANGED at 3 — one voice, never double-counted, at the reborn build as at the stale one.

THE BEFORE/AFTER PAIR, STATED PLAINLY: acknowledged FALSE at the stale build (phase 1: {"vote_id":"VOTE-0003","count":3,"acknowledged":false}) / acknowledged TRUE at the current bytes (phase 2: {"vote_id":"VOTE-0003","count":3,"acknowledged":true}). The two envelopes differ at exactly ONE field — acknowledged: false → true — the vote_id identical (VOTE-0003, the original handle), the count identical (3, unchanged), the census identical (total 3). X measured, never assumed: the re-fire read the field's value off the live ack.

THE DIAGNOSIS'S VERDICT, RULED ON THE PAIR (never the lean): THE CONNECTED SERVER'S BUILD RULED THE CAUSE — the divergence does NOT survive the restart. The byte-identical re-send read acknowledged:false at the stale build and acknowledged:true at the rebound build, the tree's bytes' threaded contract ("A byte-identical re-send acks the original (acknowledged=true, the count unchanged — one voice, never double-counted)") now the LIVE reading at every leg measured: the dedup path's ack true, the original handle carried, the count unchanged. No deeper seam at this class: the divergence was the stale build's bytes, cured at the restart. The standing hypothesis (the connected server's build versus the tree's bytes) SUPPORTED at the repro's own evidence — the before/after pair the diagnosis's datum, the phase-1 report's class (RUN-0009/0010/0011) diagnosed whole.

READ-BACK CONFIRMED: both phases' ack envelopes re-read at their bytes and quoted verbatim above; the census's count checked against phase 1's (3 = 3 records; river 3, meadow 3, willow 0 at both). The verdict ruled on the measured pair only.

PROVENANCE: phase 1's report (the before-datum, VOTE-0003's minting, the false readings at the stale build) filed earlier on this packet; this phase 2's report the closing half — the before/after pair now whole at the packet. The pair [meadow, river] of RUN-0009 remains open (llm-class records only: moho's VOTE-0002 + asi1's VOTE-0003, VOTE-0001 superseded; no human leg; quorum k=1) — the sitting's state for the operator, never this packet's subject.
