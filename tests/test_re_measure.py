# Copyright (C) 2026 Mark Losey. All rights reserved.
"""The re-measure unit's mechanism arc — the synthetic replay's machinery, clone-safe.

Purpose: the replay's machinery proven end-to-end at a synthetic n=5 chain — the
consistent log's full and reduced ranked wholes concordant at tau-b 1.0
(accept_measure REUSED, never re-implemented), the derivation's reduction priced
against C(5,2)=10, the spine's ask count the n=5 pin (6 — the alphabetical
truth, every probe's lex-earlier item the winner, the end-placement searches 1+1+2+2).
Refuses when: N/A — a test module.
Re-run: pytest tests/test_re_measure.py.
Touches: nothing — fresh in-memory stores alone, never the runtime home.
Provenance: the decision-optimization effort, packet synthesize/re-measure-patch;
the brief reports/synthesize/re-measure.md §2 (the arc's construction).
"""

from itertools import combinations

from prioritree.acceptance import accept_measure
from prioritree.derivation import AskPolicy, derive
from prioritree.registry import OperatorDeclaration, Registry
from prioritree.session import Session

_IDS: tuple[str, ...] = ("a", "b", "c", "d", "e")
_SEED: int = 7
_SAMPLE_COUNT: int = 2


def _cast_consistent(session: Session, run_id: str) -> None:
    """Cast the consistent synthetic log — every pair's lex-earlier item wins, both classes per pair."""
    for pair in combinations(_IDS, 2):
        for comparator_class in ("human", "llm"):
            session.cast_vote(run_id, pair, "prefer-a", comparator_id="synthetic", comparator_class=comparator_class)


def test_synthetic_replay_machinery() -> None:
    """The consistent log's full and reduced wholes — tau-b 1.0, the counted universe under C(5,2), the asks 7."""
    operator = OperatorDeclaration(id="synthetic-op", question="Which comes first?")
    items = [(item_id, f"label-{item_id}") for item_id in _IDS]
    # (a) the full tally's ranked whole — the full universe, every pair voted at both classes
    full_session = Session(Registry())
    full_id, _manifest, _count = full_session.register_run(items, operator=operator)
    _cast_consistent(full_session, full_id)
    full = full_session.tally_rank(full_id)
    assert full.coverage_form == "full-v1"
    # (b) the derivation at the ids — a fixed seed, AskPolicy at s=2 → the reduced universe
    reduced_session = Session(Registry())
    reduced_id, _reduced_manifest, _reduced_count = reduced_session.register_run(
        items,
        operator=operator,
        ask_policy={"kind": "binary-insertion-spine", "s": _SAMPLE_COUNT, "seed": _SEED},
    )
    _cast_consistent(reduced_session, reduced_id)
    census = reduced_session.read_vote_state(reduced_id)
    policy = AskPolicy(kind="binary-insertion-spine", s=_SAMPLE_COUNT, seed=_SEED, manifest_order=_IDS)
    derived = derive(
        frozenset(_IDS),
        _SEED,
        policy,
        [
            {
                "vote_id": record.vote_id,
                "run_id": record.run_id,
                "pair": (record.pair.item_a, record.pair.item_b),
                "winner": record.winner,
                "comparator_id": record.comparator_id,
                "comparator_class": record.comparator_class,
                "supersedes": record.supersedes,
            }
            for record in census.vote_log
        ],
    )
    # the n=5 pin: the end-placement pattern — each new item lands at the chain's end,
    # the probes the range's halvings — 1+1+2+2 = 6, never the full 10; the ceiling 8 at the middle placements
    assert len(derived.ask_order) == 6
    # (c) the reduced tally's ranked whole — the manifest carrying the ask_policy
    reduced = reduced_session.tally_rank(reduced_id)
    assert reduced.coverage_form == "spine-sampled-v1"
    # (d) the assertions: the tau-b between the two wholes 1.0 (acceptance's own measure)
    full_flat = tuple(item_id for group in full.ranked_groups for item_id in group)
    concordant, discordant, _tied = accept_measure(reduced.ranked_groups, full_flat)
    total_pairs = len(_IDS) * (len(_IDS) - 1) // 2
    tau_b = (concordant - discordant) / total_pairs
    assert tau_b == 1.0
    # the reduction priced: the counted universe under C(5, 2) = 10
    counted = sum(1 for kind in derived.license_classes.values() if kind != "closure-licensed")
    assert counted < 10
