# Copyright (C) 2026 Mark Losey. All rights reserved.
"""The session unit's edge tests — the twelve named edges (session-brief §5).

The nine grown: the corroboration era's two — the uncorroborated pair
served at raw quorum, the corroboration read off the counted set — and
the probe era's swapped-cast delegation.
"""

import contextlib

import pytest

from prioritree.registry import OperatorDeclaration, Registry
from prioritree.scheduler import Pair
from prioritree.session import ExhaustedQueue, Session
from prioritree.tally import TALLY_ALGORITHM, TallyRefusedError, TallyResult
from prioritree.votes import VotesRefusedError

_AB_PAIR = Pair(item_a="a", item_b="b")
_AC_PAIR = Pair(item_a="a", item_b="c")
_BC_PAIR = Pair(item_a="b", item_b="c")
_SCRIPT: tuple[tuple[tuple[str, str], str], ...] = (
    (("a", "b"), "prefer-a"),
    (("a", "c"), "prefer-a"),
    (("b", "c"), "tie"),
)


def _declaration() -> OperatorDeclaration:
    """Build a well-formed operator declaration (the landed suites' own form)."""
    return OperatorDeclaration(id="op-1", question="Which matters more?")


def _session() -> Session:
    """Build a fresh session over a fresh registry — the one container, the stores private."""
    return Session(Registry())


def _registered(
    session: Session,
    items: list[tuple[str, str]],
    quorum: int = 1,
) -> str:
    """Register the payload through op 1 and return the run's handle."""
    run_id, _manifest, _count = session.register_run(items, operator=_declaration(), quorum=quorum)
    return run_id


def test_end_to_end_fixture_register_vote_done_tally() -> None:
    """The gate's fixture: register, schedule, cast six (each pair human then llm), DONE.

    And the exact hand-computed emission.
    """
    session = _session()
    run_id, manifest, count = session.register_run(
        [("a", "one"), ("b", "two"), ("c", "three")],
        operator=_declaration(),
        quorum=1,
    )
    assert count == 1
    assert [row.id for row in manifest.items] == ["a", "b", "c"]
    assert session.next_pair(run_id) == ("a", "b", 0)
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="llm")
    assert session.next_pair(run_id) == ("a", "c", 0)
    session.cast_vote(run_id, ("a", "c"), "prefer-a", comparator_id="x", comparator_class="human")
    session.cast_vote(run_id, ("a", "c"), "prefer-a", comparator_id="x", comparator_class="llm")
    assert session.next_pair(run_id) == ("b", "c", 0)
    session.cast_vote(run_id, ("b", "c"), "tie", comparator_id="x", comparator_class="human")
    session.cast_vote(run_id, ("b", "c"), "tie", comparator_id="x", comparator_class="llm")
    with pytest.raises(ExhaustedQueue):
        session.next_pair(run_id)
    result = session.tally_rank(run_id)
    assert result.ranked_groups == (("a",), ("b", "c"))
    assert result.per_item_wins == {"a": 4, "b": 0, "c": 0}
    assert result.per_item_losses == {"a": 0, "b": 2, "c": 2}
    assert result.per_item_ties == {"a": 0, "b": 2, "c": 2}
    assert result.coverage.done is True
    assert result.coverage.components == (("a", "b", "c"),)
    assert result.coverage.cycle == ()
    assert result.coverage.pair_counts == {_AB_PAIR: 2, _AC_PAIR: 2, _BC_PAIR: 2}
    assert result.algorithm_version == TALLY_ALGORITHM
    assert result.algorithm_version == "win-rate-v1"


def test_done_signal_caught_by_type_three_fields() -> None:
    """The DONE signal is caught BY TYPE and carries the corroboration-aware field bytes verbatim."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two"), ("c", "three")])
    _cast_all(session, run_id)
    with pytest.raises(ExhaustedQueue) as exc_info:
        session.next_pair(run_id)
    assert exc_info.value.expected == (
        "all 3 scheduled pairs at quorum k=1 AND corroborated (>=1 human AND >=1 llm per pair)"
    )
    assert exc_info.value.found.startswith("the queue is exhausted")
    assert exc_info.value.next_action.startswith("call tally_rank")
    assert not issubclass(ExhaustedQueue, VotesRefusedError)
    assert not issubclass(ExhaustedQueue, TallyRefusedError)


def test_seam_divergence_next_pair_serves_tally_safe_halt() -> None:
    """A standing correction at k=2: the census at quorum yet UNCORROBORATED — the chain serves, the gate halts."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two")], quorum=2)
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    session.cast_vote(
        run_id,
        ("a", "b"),
        "prefer-b",
        comparator_id="x",
        comparator_class="human",
        supersedes="VOTE-0001",
    )
    # The census counts 2 (at quorum k=2) yet the counted set is ONE human vote —
    # uncorroborated: the chain SERVES the pair; the weighted gate still SAFE HALTs.
    assert session.next_pair(run_id) == ("a", "b", 2)
    with pytest.raises(TallyRefusedError) as exc_info:
        session.tally_rank(run_id)
    assert "(a, b) 1 of 2" in exc_info.value.found


def test_prefix_tally_well_defined_every_coverage_point() -> None:
    """tally_rank at every coverage prefix is a defined outcome — a TallyResult or a TallyRefusedError, never else."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two"), ("c", "three")])
    with contextlib.suppress(TallyRefusedError):
        session.tally_rank(run_id)
    for pair, winner in _SCRIPT:
        session.cast_vote(run_id, pair, winner, comparator_id="x", comparator_class="human")
        session.cast_vote(run_id, pair, winner, comparator_id="x", comparator_class="llm")
        with contextlib.suppress(TallyRefusedError):
            session.tally_rank(run_id)
    assert session.tally_rank(run_id).ranked_groups == (("a",), ("b", "c"))


def test_five_ops_present_and_wired() -> None:
    """The five ruled ops exist on Session and the flow proves each wiring end to end."""
    session = _session()
    for op_name in ("register_run", "next_pair", "cast_vote", "read_vote_state", "tally_rank"):
        assert callable(getattr(session, op_name))
    run_id, _manifest, _count = session.register_run([("a", "one"), ("b", "two")], operator=_declaration())
    census = session.read_vote_state(run_id)
    assert census.run_id == run_id
    assert census.vote_log == ()
    assert session.next_pair(run_id) == ("a", "b", 0)
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    landed = session.read_vote_state(run_id)
    assert len(landed.vote_log) == 1
    assert landed.per_pair_counts[_AB_PAIR] == 1
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="llm")
    result = session.tally_rank(run_id)
    assert isinstance(result, TallyResult)
    assert result.ranked_groups == (("a",), ("b",))


def test_register_refusals_wrapped_one_grammar() -> None:
    """Duplicate ids and the single item land as VotesRefusedError carrying the registry's fields."""
    # The store unchanged: the miss never lands.
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two")])
    with pytest.raises(VotesRefusedError) as duplicate:
        session.register_run([("a", "one"), ("a", "again")], operator=_declaration())
    assert duplicate.value.expected == "all item ids unique within the payload"
    assert duplicate.value.found == "duplicate id 'a' at positions 0, 1"
    assert duplicate.value.next_action == (
        "disambiguate — one id per row; even trusted-source payloads are untrusted bytes"
    )
    with pytest.raises(VotesRefusedError) as single:
        session.register_run([("a", "one")], operator=_declaration())
    assert single.value.expected == "at least 2 item rows (a comparison needs a pair)"
    assert single.value.found == "1 item row"
    assert single.value.next_action.startswith("register at least two rows")
    assert session.read_vote_state(run_id).vote_log == ()


def test_unknown_run_miss_one_refusal_type() -> None:
    """Every op on the unknown run speaks VotesRefusedError — one refusal type at the public face."""
    session = _session()
    with pytest.raises(VotesRefusedError) as scheduled:
        session.next_pair("RUN-9999")
    assert scheduled.value.found == "'RUN-9999'"
    with pytest.raises(VotesRefusedError):
        session.tally_rank("RUN-9999")
    with pytest.raises(VotesRefusedError):
        session.cast_vote("RUN-9999", ("a", "b"), "tie", comparator_id="x", comparator_class="human")
    with pytest.raises(VotesRefusedError):
        session.read_vote_state("RUN-9999")


def test_zero_vote_run_first_pair_count_zero() -> None:
    """The fresh run's next_pair returns the first scheduled pair with count 0 — a value, pure across re-calls."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two"), ("c", "three")])
    assert session.next_pair(run_id) == ("a", "b", 0)
    session.cast_vote(run_id, ("b", "c"), "tie", comparator_id="x", comparator_class="human")
    assert session.next_pair(run_id) == ("a", "b", 0)


def test_quorum_two_partial_returns_count_one() -> None:
    """At k=2 one vote keeps the pair first — next_pair returns it with its census count 1."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two")], quorum=2)
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    assert session.next_pair(run_id) == ("a", "b", 1)


def test_uncorroborated_pair_served_at_raw_quorum() -> None:
    """RUN-0008's shape: a pair at quorum with llm votes only stays SERVED until a human corroborates."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two")])
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="llm")
    session.cast_vote(run_id, ("a", "b"), "prefer-b", comparator_id="y", comparator_class="llm")
    assert session.next_pair(run_id) == ("a", "b", 2)  # at quorum k=1 on the census, uncorroborated -> SERVED
    session.cast_vote(run_id, ("a", "b"), "tie", comparator_id="z", comparator_class="human")
    with pytest.raises(ExhaustedQueue):
        session.next_pair(run_id)


def test_corroboration_reads_the_counted_set() -> None:
    """A superseded vote's class never corroborates — the consult reads the counted (weighted) set."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two")])
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="llm")
    session.cast_vote(
        run_id,
        ("a", "b"),
        "prefer-b",
        comparator_id="x",
        comparator_class="human",
        supersedes="VOTE-0002",
    )
    # The llm vote superseded by a human correction: the counted set is human+human — uncorroborated.
    assert session.next_pair(run_id) == ("a", "b", 3)
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="y", comparator_class="llm")
    with pytest.raises(ExhaustedQueue):
        session.next_pair(run_id)


def _cast_all(session: Session, run_id: str) -> None:
    """Cast the three-pair script corroborated through op 3 (human then llm per pair, one tie among the verdicts)."""
    for pair, winner in _SCRIPT:
        session.cast_vote(run_id, pair, winner, comparator_id="x", comparator_class="human")
        session.cast_vote(run_id, pair, winner, comparator_id="x", comparator_class="llm")


def test_swapped_cast_delegation_maps_canonical() -> None:
    """The session's cast with the swapped presentation delegates whole — the record canonical + mapped."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two")])
    _handle, record, _count, _ack = session.cast_vote(
        run_id,
        ("b", "a"),
        "prefer-a",
        comparator_id="x",
        comparator_class="human",
        presentation_order="swapped",
    )
    assert record.pair == _AB_PAIR
    assert record.winner == "prefer-b"
    assert record.presentation_order == "swapped"


def test_done_signal_rescoped_string() -> None:
    """The spine-policy DONE's expected carries the WITH form — the derived counted set, never the queue's length."""
    session = _session()
    run_id, _manifest, _count = session.register_run(
        [("a", "one"), ("b", "two"), ("c", "three"), ("d", "four")],
        operator=_declaration(),
        quorum=1,
        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
    )
    # The spine's four asked pairs as the walk serves them (the prefer-a
    # stream settles the chain a > b > c > d); the fifth counted pair is
    # the s=1 verify-sample drawn from the closure-licensed skips.
    for pair in (("a", "b"), ("b", "c"), ("b", "d"), ("c", "d")):
        assert session.next_pair(run_id) == (pair[0], pair[1], 0)
        session.cast_vote(run_id, pair, "prefer-a", comparator_id="x", comparator_class="human")
        session.cast_vote(run_id, pair, "prefer-a", comparator_id="x", comparator_class="llm")
    with pytest.raises(ExhaustedQueue) as exc_info:
        session.next_pair(run_id)
    assert exc_info.value.expected == (
        "all 5 counted pairs (the spine's asked pairs WITH the verify-samples AND the converted "
        "pairs) at quorum k=1 AND corroborated (>=1 human AND >=1 llm per pair); the licensed "
        "skips waived at the floor's per-pair law, audited at the s-sample"
    )
    # The WITH form's proof: 8 votes over the 4 spine-asked pairs — the 5th
    # counted pair (the verify-sample) never asked, the waived skip never served.
    assert len(session.read_vote_state(run_id).vote_log) == 8


def test_serve_walk_spine_order() -> None:
    """The spine-policy walk serves ask_order then re_asks (the converted pair) — never the id-sorted schedule."""
    session = _session()
    run_id, _manifest, _count = session.register_run(
        [("a", "one"), ("b", "two"), ("c", "three"), ("d", "four")],
        operator=_declaration(),
        quorum=1,
        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 11},
    )
    # The ties hold every probe's verdict None, so the derivation's ask_order
    # stays fixed across calls — the served sequence IS the spine's probe
    # order: ("a", "b"), ("a", "c"), ("b", "c"), ("b", "d"), ("c", "d").
    for pair in (("a", "b"), ("a", "c"), ("b", "c"), ("b", "d"), ("c", "d")):
        assert session.next_pair(run_id) == (pair[0], pair[1], 0)
        # The census-aware pick preserved at the spine's head: the human-only
        # cast leaves the pair at raw quorum yet UNCORROBORATED — re-served.
        session.cast_vote(run_id, pair, "tie", comparator_id="x", comparator_class="human")
        assert session.next_pair(run_id) == (pair[0], pair[1], 1)
        session.cast_vote(run_id, pair, "tie", comparator_id="x", comparator_class="llm")
    # The path-certificate law's conversion (tie-cure.md §1c): the all-tie
    # probes contribute no edge, so the unprobed ("a", "d") never paths —
    # never licensed, never drawn; it enters the ask-set riding re_asks and
    # the walk serves it after the spine's probes (the live ask owed).
    assert session.next_pair(run_id) == ("a", "d", 0)
    session.cast_vote(run_id, ("a", "d"), "tie", comparator_id="x", comparator_class="human")
    assert session.next_pair(run_id) == ("a", "d", 1)
    session.cast_vote(run_id, ("a", "d"), "tie", comparator_id="x", comparator_class="llm")
    with pytest.raises(ExhaustedQueue):
        session.next_pair(run_id)
    # Never the id-sorted full schedule: its third pair ("a", "d") rides the
    # conversion alone — the dressed license dead (the closure-licensed pool
    # empty at the tie probes, no verify-sample drawn), the pair served and
    # corroborated at its two tie votes.
    assert session.read_vote_state(run_id).per_pair_counts[Pair(item_a="a", item_b="d")] == 2


def test_corroboration_state_counted_set_only() -> None:
    """A superseded vote's class never corroborates; judged only at quorum AND corroborated."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two")])
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="x", comparator_class="llm")
    session.cast_vote(
        run_id,
        ("a", "b"),
        "prefer-b",
        comparator_id="x",
        comparator_class="human",
        supersedes="VOTE-0002",
    )
    state = session.corroboration_state(run_id)
    # The counted set is human+human — the superseded llm's class never corroborates.
    assert state.pair_class_counts == {"a|b": {"human": 2, "llm": 0}}
    assert state.judged == 0  # at quorum on the census, uncorroborated on the counted set
    assert state.total == 1
    session.cast_vote(run_id, ("a", "b"), "prefer-a", comparator_id="y", comparator_class="llm")
    done = session.corroboration_state(run_id)
    assert done.pair_class_counts == {"a|b": {"human": 2, "llm": 1}}
    assert done.judged == 1
    assert done.total == 1


def test_corroboration_state_empty_run_zero_of_total() -> None:
    """The fresh run: judged 0, total C(3,2)=3, every class 0."""
    session = _session()
    run_id = _registered(session, [("a", "one"), ("b", "two"), ("c", "three")])
    state = session.corroboration_state(run_id)
    assert state.pair_class_counts == {
        "a|b": {"human": 0, "llm": 0},
        "a|c": {"human": 0, "llm": 0},
        "b|c": {"human": 0, "llm": 0},
    }
    assert state.judged == 0
    assert state.total == 3
