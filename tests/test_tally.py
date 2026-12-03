# Copyright (C) 2026 Mark Losey. All rights reserved.
"""The tally unit's edge tests — the twenty-five named edges (tally-brief §5).

The twelve grown by the corroboration floor's nine, the halt render's
three, the presentation_order-unread pin.

The fixtures-alone bar (edge 10, the suite-wide discipline): every fixture is a
frozen RunManifest plus a tuple of frozen VoteRecords built directly — ZERO
store imports (no Registry, no VoteLedger, no VoteCensus anywhere); this file's
own import list is the evidence, verified at the read-back.
"""

import dataclasses
from collections.abc import Sequence

import pytest

from prioritree.derivation import AskPolicy, derive, served_subset_declared
from prioritree.registry import ItemRow, OperatorDeclaration, RunManifest
from prioritree.scheduler import Pair, schedule_pairs
from prioritree.tally import (
    PREFER_A,
    PREFER_B,
    TALLY_ALGORITHM,
    TIE,
    TallyRefusedError,
    preview_votes,
    tally_votes,
)
from prioritree.votes import VoteRecord

_RUN_ID = "RUN-0001"
_STAMP = "2026-11-20T00:00:00+00:00"
_AB_PAIR = Pair(item_a="a", item_b="b")
_AC_PAIR = Pair(item_a="a", item_b="c")
_AD_PAIR = Pair(item_a="a", item_b="d")
_BC_PAIR = Pair(item_a="b", item_b="c")
_BD_PAIR = Pair(item_a="b", item_b="d")
_CD_PAIR = Pair(item_a="c", item_b="d")


def _manifest(item_ids: Sequence[str], quorum: int = 1) -> RunManifest:
    """Build a frozen manifest over the ids — fixtures only, no store anywhere."""
    rows = tuple(ItemRow(id=item_id, label=f"label-{item_id}") for item_id in item_ids)
    return RunManifest(
        run_id=_RUN_ID,
        items=rows,
        operator=OperatorDeclaration(id="op-1", question="Which matters more?"),
        quorum=quorum,
        registered_at=_STAMP,
    )


def _vote(
    vote_id: str,
    pair: Pair,
    winner: str,
    *,
    comparator_class: str = "human",
    notes: str | None = None,
    supersedes: str | None = None,
) -> VoteRecord:
    """Build one frozen vote record -- fixtures only, no store anywhere."""
    return VoteRecord(
        vote_id=vote_id,
        run_id=_RUN_ID,
        pair=pair,
        winner=winner,
        comparator_id="x",
        comparator_class=comparator_class,
        recorded_at=_STAMP,
        notes=notes,
        supersedes=supersedes,
    )


def _perfect_order_votes() -> tuple[VoteRecord, ...]:
    """Build the hand-computed n=4 perfect order — a>b, a>c, a>d, b>c, b>d, c>d."""
    return (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
        _vote("VOTE-0004", _AC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0005", _AD_PAIR, PREFER_A),
        _vote("VOTE-0006", _AD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0007", _BC_PAIR, PREFER_A),
        _vote("VOTE-0008", _BC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0009", _BD_PAIR, PREFER_A),
        _vote("VOTE-0010", _BD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0011", _CD_PAIR, PREFER_A),
        _vote("VOTE-0012", _CD_PAIR, PREFER_A, comparator_class="llm"),
    )


def test_purity_permuted_multiset_byte_identical() -> None:
    """The same vote multiset in two cast orders tallies to equal TallyResult values."""
    manifest = _manifest(["a", "b", "c", "d"])
    forward = _perfect_order_votes()
    backward = tuple(reversed(forward))
    assert tally_votes(manifest, backward) == tally_votes(manifest, forward)


def test_hand_computed_known_answer_full_emission() -> None:
    """The n=4 perfect order emits the hand-computed whole — every field asserted."""
    result = tally_votes(_manifest(["a", "b", "c", "d"]), _perfect_order_votes())
    assert result.ranked_groups == (("a",), ("b",), ("c",), ("d",))
    assert result.per_item_wins == {"a": 6, "b": 4, "c": 2, "d": 0}
    assert result.per_item_losses == {"a": 0, "b": 2, "c": 4, "d": 6}
    assert result.per_item_ties == {"a": 0, "b": 0, "c": 0, "d": 0}
    assert result.coverage.done is True
    assert result.coverage.components == (("a", "b", "c", "d"),)
    assert result.coverage.cycle == ()
    assert result.coverage.pair_counts == {
        _AB_PAIR: 2,
        _AC_PAIR: 2,
        _AD_PAIR: 2,
        _BC_PAIR: 2,
        _BD_PAIR: 2,
        _CD_PAIR: 2,
    }
    assert result.coverage.pair_class_counts == {
        "a|b": {"human": 1, "llm": 1},
        "a|c": {"human": 1, "llm": 1},
        "a|d": {"human": 1, "llm": 1},
        "b|c": {"human": 1, "llm": 1},
        "b|d": {"human": 1, "llm": 1},
        "c|d": {"human": 1, "llm": 1},
    }
    assert result.algorithm_version == TALLY_ALGORITHM


def test_every_coverage_prefix_defined() -> None:
    """Every coverage prefix of the n=3 sequence is a defined outcome — never partial, never silent."""
    manifest = _manifest(["a", "b", "c"])
    script = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, PREFER_B),
        _vote("VOTE-0004", _AC_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0005", _BC_PAIR, PREFER_A),
        _vote("VOTE-0006", _BC_PAIR, PREFER_A, comparator_class="llm"),
    )
    with pytest.raises(TallyRefusedError) as prefix_0:
        tally_votes(manifest, script[:0])
    assert prefix_0.value.found == (
        "zero-coverage items: a, b, c; components: (a), (b), (c); "
        "under-quorum pairs: (a, b) 0 of 1, (a, c) 0 of 1, (b, c) 0 of 1; "
        "uncorroborated pairs: (a, b) missing human, llm, (a, c) missing human, llm, "
        "(b, c) missing human, llm"
    )
    with pytest.raises(TallyRefusedError) as prefix_1:
        tally_votes(manifest, script[:1])
    assert prefix_1.value.found == (
        "zero-coverage items: c; components: (a, b), (c); "
        "under-quorum pairs: (a, c) 0 of 1, (b, c) 0 of 1; "
        "uncorroborated pairs: (a, b) missing llm, (a, c) missing human, llm, "
        "(b, c) missing human, llm"
    )
    with pytest.raises(TallyRefusedError) as prefix_2:
        tally_votes(manifest, script[:2])
    assert prefix_2.value.found == (
        "zero-coverage items: c; components: (a, b), (c); "
        "under-quorum pairs: (a, c) 0 of 1, (b, c) 0 of 1; "
        "uncorroborated pairs: (a, c) missing human, llm, (b, c) missing human, llm"
    )
    with pytest.raises(TallyRefusedError) as prefix_3:
        tally_votes(manifest, script[:3])
    assert prefix_3.value.found == (
        "under-quorum pairs: (b, c) 0 of 1; uncorroborated pairs: (a, c) missing llm, (b, c) missing human, llm"
    )
    with pytest.raises(TallyRefusedError) as prefix_4:
        tally_votes(manifest, script[:4])
    assert prefix_4.value.found == (
        "under-quorum pairs: (b, c) 0 of 1; uncorroborated pairs: (b, c) missing human, llm"
    )
    with pytest.raises(TallyRefusedError) as prefix_5:
        tally_votes(manifest, script[:5])
    assert prefix_5.value.found == "uncorroborated pairs: (b, c) missing llm"
    assert isinstance(tally_votes(manifest, script[:6]).ranked_groups, tuple)


def test_cycle_structural_named_done() -> None:
    """The Condorcet triple is DONE — one shared group, the cycle named, never an error."""
    manifest = _manifest(["a", "b", "c"])
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_B),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0003", _BC_PAIR, PREFER_B),
        _vote("VOTE-0004", _BC_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0005", _AC_PAIR, PREFER_A),
        _vote("VOTE-0006", _AC_PAIR, PREFER_A, comparator_class="llm"),
    )
    result = tally_votes(manifest, votes)
    assert result.ranked_groups == (("a", "b", "c"),)
    assert result.per_item_wins == {"a": 2, "b": 2, "c": 2}
    assert result.per_item_losses == {"a": 2, "b": 2, "c": 2}
    assert result.per_item_ties == {"a": 0, "b": 0, "c": 0}
    assert result.coverage.done is True
    assert result.coverage.components == (("a", "b", "c"),)
    assert set(result.coverage.cycle) == {("a", "c"), ("b", "a"), ("c", "b")}
    assert result.coverage.pair_counts == {_AB_PAIR: 2, _AC_PAIR: 2, _BC_PAIR: 2}


def test_tie_break_exact_integer_grouping() -> None:
    """Equal exact scores share ONE group; distinct rationals stay separated — floats can collapse them."""
    manifest = _manifest(["a", "b", "c", "d"])
    tied_votes = (
        _vote("VOTE-0001", _AC_PAIR, PREFER_A),
        _vote("VOTE-0002", _AC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0003", _AD_PAIR, PREFER_A),
        _vote("VOTE-0004", _AD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0005", _BC_PAIR, PREFER_A),
        _vote("VOTE-0006", _BC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0007", _BD_PAIR, PREFER_A),
        _vote("VOTE-0008", _BD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0009", _AB_PAIR, TIE),
        _vote("VOTE-0010", _AB_PAIR, TIE, comparator_class="llm"),
        _vote("VOTE-0011", _CD_PAIR, TIE),
        _vote("VOTE-0012", _CD_PAIR, TIE, comparator_class="llm"),
    )
    result = tally_votes(manifest, tied_votes)
    assert result.ranked_groups == (("a", "b"), ("c", "d"))
    assert tally_votes(manifest, tied_votes) == result
    distinct_votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
        _vote("VOTE-0004", _AC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0005", _BC_PAIR, PREFER_A),
        _vote("VOTE-0006", _BC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0007", _BD_PAIR, PREFER_A),
        _vote("VOTE-0008", _BD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0009", _CD_PAIR, PREFER_A),
        _vote("VOTE-0010", _CD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0011", _AD_PAIR, PREFER_A),
        _vote("VOTE-0012", _AD_PAIR, PREFER_A, comparator_class="llm"),
    )
    distinct_result = tally_votes(manifest, distinct_votes)
    assert distinct_result.ranked_groups == (("a",), ("b",), ("c",), ("d",))


def test_quorum_leg_safe_halt_names_shortfall() -> None:
    """The k=2 shortfall is a SAFE HALT — found names the pair 1 of 2; next_action the missing vote."""
    manifest = _manifest(["a", "b", "c"], quorum=2)
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A),
        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
        _vote("VOTE-0004", _BC_PAIR, PREFER_A),
    )
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert "(b, c) 1 of 2" in exc_info.value.found
    assert "(b, c) needs 1 more" in exc_info.value.next_action
    assert "quorum needs MORE VOTES on existing pairs" in exc_info.value.next_action


def test_isolation_and_connectivity_legs_named() -> None:
    """Isolation names the isolated id, the components, and the bridging pair — every leg's finding."""
    single_manifest = _manifest(["a", "b", "c"])
    single_votes = (_vote("VOTE-0001", _AB_PAIR, PREFER_A),)
    with pytest.raises(TallyRefusedError) as single:
        tally_votes(single_manifest, single_votes)
    assert "zero-coverage items: c" in single.value.found
    assert "components: (a, b), (c)" in single.value.found
    assert "(a, c)" in single.value.next_action
    assert "connectivity needs NEW comparisons" in single.value.next_action
    two_manifest = _manifest(["a", "b", "c", "d"])
    two_votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _CD_PAIR, PREFER_A),
    )
    with pytest.raises(TallyRefusedError) as two:
        tally_votes(two_manifest, two_votes)
    assert "components: (a, b), (c, d)" in two.value.found
    assert "(a, c)" in two.value.next_action
    with pytest.raises(TallyRefusedError) as empty:
        tally_votes(_manifest(["a", "b", "c"]), ())
    assert empty.value.found == (
        "zero-coverage items: a, b, c; components: (a), (b), (c); "
        "under-quorum pairs: (a, b) 0 of 1, (a, c) 0 of 1, (b, c) 0 of 1; "
        "uncorroborated pairs: (a, b) missing human, llm, (a, c) missing human, llm, "
        "(b, c) missing human, llm"
    )


def test_supersession_weighting_chain_and_fork() -> None:
    """The exclusion set E counts the correction, excludes the cited — the chain's tip, the fork's both."""
    correction_manifest = _manifest(["a", "b"])
    correction_votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, notes="clerical fix", supersedes="VOTE-0001"),
        _vote("VOTE-0003", _AB_PAIR, PREFER_B, comparator_class="llm", notes="clerical fix", supersedes="VOTE-0001"),
    )
    result = tally_votes(correction_manifest, correction_votes)
    assert result.per_item_wins == {"a": 0, "b": 2}
    assert result.per_item_losses == {"a": 2, "b": 0}
    assert result.coverage.pair_counts == {_AB_PAIR: 2}
    chain_manifest = _manifest(["a", "b"], quorum=1)
    chain_votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, supersedes="VOTE-0001"),
        _vote("VOTE-0003", _AB_PAIR, TIE, supersedes="VOTE-0002"),
        _vote("VOTE-0004", _AB_PAIR, TIE, comparator_class="llm", supersedes="VOTE-0002"),
    )
    chain_result = tally_votes(chain_manifest, chain_votes)
    assert chain_result.per_item_ties == {"a": 2, "b": 2}
    assert chain_result.per_item_wins == {"a": 0, "b": 0}
    fork_manifest = _manifest(["a", "b"], quorum=2)
    fork_votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0004", _AB_PAIR, PREFER_A, supersedes="VOTE-0001"),
        _vote("VOTE-0005", _AB_PAIR, PREFER_B, comparator_class="llm", supersedes="VOTE-0001"),
    )
    fork_result = tally_votes(fork_manifest, fork_votes)
    assert fork_result.per_item_wins == {"a": 1, "b": 1}
    assert fork_result.per_item_losses == {"a": 1, "b": 1}
    assert fork_result.coverage.pair_counts == {_AB_PAIR: 2}
    quorum_manifest = _manifest(["a", "b"], quorum=2)
    quorum_votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, notes="clerical fix", supersedes="VOTE-0001"),
    )
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(quorum_manifest, quorum_votes)
    assert "(a, b) 1 of 2" in exc_info.value.found


def test_no_score_field_consumption() -> None:
    """The consumed records are VoteRecords with NO score field — the Parnas fold, by construction."""
    record_fields = {field.name for field in dataclasses.fields(VoteRecord)}
    assert "score" not in record_fields
    manifest = _manifest(["a", "b"])
    votes = (
        _vote("VOTE-0001", _AB_PAIR, TIE),
        _vote("VOTE-0002", _AB_PAIR, TIE, comparator_class="llm"),
    )
    result = tally_votes(manifest, votes)
    assert result.per_item_ties == {"a": 2, "b": 2}


def test_version_stamp_constant_and_byte_identical_rerun() -> None:
    """The emission's algorithm_version is exactly TALLY_ALGORITHM; re-runs byte-identical."""
    manifest = _manifest(["a", "b", "c", "d"])
    votes = _perfect_order_votes()
    first = tally_votes(manifest, votes)
    assert first.algorithm_version == "win-rate-v1"
    assert first.algorithm_version == TALLY_ALGORITHM
    assert tally_votes(manifest, votes) == first


def test_weighted_vs_census_seam() -> None:
    """The raw pair count is 2 but the weighted count is 1 — the gate rides the weighted, the seam pinned."""
    manifest = _manifest(["a", "b"], quorum=2)
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, notes="clerical fix", supersedes="VOTE-0001"),
    )
    assert len(votes) == 2
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert "(a, b) 1 of 2" in exc_info.value.found
    assert "(a, b) needs 1 more" in exc_info.value.next_action
    with pytest.raises(TallyRefusedError) as corroboration:
        tally_votes(_manifest(["a", "b"]), votes)
    assert corroboration.value.found == "uncorroborated pairs: (a, b) missing llm"
    assert corroboration.value.next_action == (
        "cast the corroborating votes: (a, b) needs llm — corroboration needs its human, llm votes on existing pairs"
    )


def test_floor_both_classes_pass_done() -> None:
    """k=1 with one human AND one llm per pair -> DONE: the corroboration floor's pass form."""
    manifest = _manifest(["a", "b", "c"])
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
        _vote("VOTE-0004", _AC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0005", _BC_PAIR, PREFER_A),
        _vote("VOTE-0006", _BC_PAIR, PREFER_A, comparator_class="llm"),
    )
    result = tally_votes(manifest, votes)
    assert result.coverage.done is True
    assert result.ranked_groups == (("a",), ("b",), ("c",))
    assert result.per_item_wins == {"a": 4, "b": 2, "c": 0}
    assert result.coverage.pair_counts == {_AB_PAIR: 2, _AC_PAIR: 2, _BC_PAIR: 2}


def test_floor_human_only_halt_names_missing_llm() -> None:
    """Quorum met, all human -> the halt's found names the missing llm; the quorum section absent."""
    manifest = _manifest(["a", "b"])
    votes = (_vote("VOTE-0001", _AB_PAIR, PREFER_A),)
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert exc_info.value.found == "uncorroborated pairs: (a, b) missing llm"
    assert "under-quorum" not in exc_info.value.found
    assert exc_info.value.next_action == (
        "cast the corroborating votes: (a, b) needs llm — corroboration needs its human, llm votes on existing pairs"
    )


def test_floor_llm_only_halt_names_missing_human() -> None:
    """The mirror: quorum met, all llm -> the found names the missing human."""
    manifest = _manifest(["a", "b"])
    votes = (_vote("VOTE-0001", _AB_PAIR, PREFER_A, comparator_class="llm"),)
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert exc_info.value.found == "uncorroborated pairs: (a, b) missing human"


def test_floor_conjunction_k2_two_human_zero_llm() -> None:
    """k=2 with 2 human 0 llm on the pair: the quorum leg passes, the floor fails -- never an OR."""
    manifest = _manifest(["a", "b", "c"], quorum=2)
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A),
        _vote("VOTE-0003", _AC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0004", _AC_PAIR, PREFER_A),
        _vote("VOTE-0005", _BC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0006", _BC_PAIR, PREFER_A),
    )
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert exc_info.value.found == "uncorroborated pairs: (a, b) missing llm"
    assert "under-quorum" not in exc_info.value.found


def test_floor_superseded_class_does_not_corroborate() -> None:
    """A SUPERSEDED human vote's class does not corroborate: the floor rides the weighted set."""
    manifest = _manifest(["a", "b"])
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm", supersedes="VOTE-0001"),
    )
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert exc_info.value.found == "uncorroborated pairs: (a, b) missing human"


def test_floor_stamp_not_identity() -> None:
    """The class from the STAMPS, never the identity: one id both classes passes; two ids one class halts."""
    manifest = _manifest(["a", "b"])
    one_id = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
    )
    assert tally_votes(manifest, one_id).coverage.done is True
    two_ids = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        dataclasses.replace(_vote("VOTE-0002", _AB_PAIR, PREFER_A), comparator_id="y"),
    )
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, two_ids)
    assert exc_info.value.found == "uncorroborated pairs: (a, b) missing llm"


def test_floor_zero_vote_pair_names_both_classes() -> None:
    """The 0-vote pair: both classes named -- the empty counts' truth, in the legs' own sections."""
    manifest = _manifest(["a", "b", "c"])
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
    )
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert "under-quorum pairs: (a, c) 0 of 1, (b, c) 0 of 1" in exc_info.value.found
    assert "uncorroborated pairs: (a, c) missing human, llm, (b, c) missing human, llm" in exc_info.value.found


def test_datum_pair_class_counts_named_at_done() -> None:
    """The datum's pair_class_counts: the corroboration named in the coverage data, never hidden."""
    manifest = _manifest(["a", "b"])
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
    )
    result = tally_votes(manifest, votes)
    assert result.coverage.pair_class_counts == {"a|b": {"human": 1, "llm": 1}}


def test_floor_purity_permuted_multiset_with_class_mix() -> None:
    """The same class-mixed multiset in two cast orders tallies byte-identical -- the purity holds."""
    manifest = _manifest(["a", "b", "c"])
    forward = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, TIE),
        _vote("VOTE-0004", _AC_PAIR, TIE, comparator_class="llm"),
        _vote("VOTE-0005", _BC_PAIR, PREFER_A),
        _vote("VOTE-0006", _BC_PAIR, PREFER_B, comparator_class="llm"),
    )
    backward = tuple(reversed(forward))
    assert tally_votes(manifest, backward) == tally_votes(manifest, forward)


def test_halt_found_names_both_cures() -> None:
    """One run, both gap kinds: an at-quorum-human-only pair AND an under-quorum pair -> both sections."""
    manifest = _manifest(["a", "b", "c"])
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AC_PAIR, PREFER_A),
    )
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert "under-quorum pairs: (b, c) 0 of 1" in exc_info.value.found
    assert (
        "uncorroborated pairs: (a, b) missing llm, (a, c) missing llm, (b, c) missing human, llm"
        in exc_info.value.found
    )


def test_halt_expected_names_full_conjunction() -> None:
    """The expected names the FULL conjunction: quorum AND corroboration -- the gate's one meaning."""
    manifest = _manifest(["a", "b"])
    votes = (_vote("VOTE-0001", _AB_PAIR, PREFER_A),)
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert exc_info.value.expected == (
        "the coverage gate met: no zero-coverage item, the comparison graph connected, "
        "every pair at quorum k=1 AND corroborated (>=1 human AND >=1 llm per pair)"
    )


def test_halt_next_action_two_cures_distinct() -> None:
    """The two gap kinds taught distinctly: MORE VOTES vs BOTH CLASSES -- never conflated."""
    manifest = _manifest(["a", "b", "c"])
    votes = (_vote("VOTE-0001", _AB_PAIR, PREFER_A),)
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert "quorum needs MORE VOTES on existing pairs" in exc_info.value.next_action
    assert "corroboration needs its human, llm votes on existing pairs" in exc_info.value.next_action
    assert exc_info.value.next_action.startswith("cast the bridging pairs")


def test_refusal_three_fields_same_type() -> None:
    """ONE refusal type at the halt: TallyRefusedError's three fields together, no new exception."""
    manifest = _manifest(["a", "b"])
    votes = (_vote("VOTE-0001", _AB_PAIR, PREFER_A),)
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    refusal = exc_info.value
    assert (refusal.found, refusal.next_action) == (
        "uncorroborated pairs: (a, b) missing llm",
        (
            "cast the corroborating votes: (a, b) needs llm"
            " — corroboration needs its human, llm votes on existing pairs"
        ),
    )
    assert refusal.expected.startswith("the coverage gate met")


def test_presentation_order_never_read_at_the_count() -> None:
    """The swapped-presentation record counts exactly as its canonical-frame twin — R12 held over both forms."""
    manifest = _manifest(["a", "b"])
    canonical_log = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
    )
    both_orders_log = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        dataclasses.replace(
            _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
            presentation_order="swapped",
        ),
    )
    # The tally's emission byte-identical over both presentation forms — the
    # count reads the canonical pair + the mapped winner, never the field.
    assert tally_votes(manifest, both_orders_log) == tally_votes(manifest, canonical_log)
    # The flip pair nets one win each — the mapped winner counted positionally.
    result = tally_votes(manifest, both_orders_log)
    assert result.per_item_wins == {"a": 1, "b": 1}
    assert result.per_item_losses == {"a": 1, "b": 1}
    assert result.coverage.done is True


def test_served_subset_declared_invariant() -> None:
    """The derived schedule's served pairs sit inside the declared universe — the classes covering it exactly."""
    ids = frozenset({"a", "b", "c", "d", "e"})
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("a", "b", "c", "d", "e"),
    )
    # The empty log's honest spine (the pure function needs no run): every probe
    # reads None — the tie law places each new item LEFT, the chain settles
    # reverse-sorted at 8 probes asked, the never-probed ("a", "d") and ("a", "e")
    # closure-licensed with one drawn into the s=1 verify-sample, the re-asks
    # empty (no counted verdict to contradict).
    vote_log: list[dict[str, object]] = []
    schedule = derive(ids, 7, policy, vote_log)
    declared = {(scheduled.item_a, scheduled.item_b) for scheduled in schedule_pairs(ids)}
    # The invariant: every asked and re-asked pair inside schedule_pairs' universe.
    assert served_subset_declared(schedule, ids) is True
    assert set(schedule.ask_order) <= declared
    assert set(schedule.re_asks) <= declared
    # The coverage: the counted + closure-licensed + verify-sampled classes ARE the
    # declared universe exactly — no pair unclassed, no classed pair outside.
    assert set(schedule.license_classes) == declared
    assert set(schedule.license_classes.values()) <= {"counted", "closure-licensed", "verify-sampled"}


def test_validator_catches_dressed_license() -> None:
    """A closure-licensed pair the counted graph cannot path — the validator's refusal, the pair named."""
    manifest = dataclasses.replace(
        _manifest(["a", "b", "c", "d", "e", "f", "g", "h"]),
        ask_policy={"kind": "binary-insertion-spine", "s": 10, "seed": 11},
    )
    # The spine's eleven in-run probe votes settle the chain a > b > c > d > h > e > f > g
    # — h placed left of f by the (f, h) probe's foreign-run verdict and left of e by
    # the tie law (its last probe unvoted), so h's lone license-time edge out rides the
    # foreign-run record the counted graph never carries while the never-asked pair
    # (g, h) survives the seed-11 draw closure-licensed: a dressed license.
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _BC_PAIR, PREFER_A),
        _vote("VOTE-0003", _BD_PAIR, PREFER_A),
        _vote("VOTE-0004", _CD_PAIR, PREFER_A),
        _vote("VOTE-0005", Pair(item_a="c", item_b="e"), PREFER_A),
        _vote("VOTE-0006", Pair(item_a="d", item_b="e"), PREFER_A),
        _vote("VOTE-0007", Pair(item_a="c", item_b="f"), PREFER_A),
        _vote("VOTE-0008", Pair(item_a="e", item_b="f"), PREFER_A),
        _vote("VOTE-0009", Pair(item_a="d", item_b="g"), PREFER_A),
        _vote("VOTE-0010", Pair(item_a="f", item_b="g"), PREFER_A),
        _vote("VOTE-0011", Pair(item_a="d", item_b="h"), PREFER_A),
        dataclasses.replace(_vote("VOTE-0012", Pair(item_a="f", item_b="h"), PREFER_B), run_id="RUN-0002"),
    )
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert exc_info.value.expected == (
        "every closure-licensed pair pathed in the counted graph and no tie-carried pair pathed "
        "(the license's assertion direction — the chain-earlier reaches the chain-later)"
    )
    assert exc_info.value.found == "dressed licenses (unpathed): (g, h)"
    assert exc_info.value.next_action == "a validator failure is a derivation bug — never cured by voting"


def test_gate_rescoped_universe() -> None:
    """The policy-keyed gate passes at the spine-sampled universe; the legacy emission the pre-pilot whole."""
    spine_manifest = dataclasses.replace(
        _manifest(["a", "b", "c", "d"]),
        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
    )
    # The spine's four asks (the prefer-a stream settles the chain a > b > c > d)
    # plus the seed-7 s=1 draw's verify-sample (a, c) — the remaining licensed
    # skip (a, d) WAIVED at the gate's demand, never voted: ten votes, both
    # classes on every counted pair, the tally whole at the reduced coverage.
    spine_votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0003", _BC_PAIR, PREFER_A),
        _vote("VOTE-0004", _BC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0005", _BD_PAIR, PREFER_A),
        _vote("VOTE-0006", _BD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0007", _CD_PAIR, PREFER_A),
        _vote("VOTE-0008", _CD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0009", _AC_PAIR, PREFER_A),
        _vote("VOTE-0010", _AC_PAIR, PREFER_A, comparator_class="llm"),
    )
    spine = tally_votes(spine_manifest, spine_votes)
    assert spine.coverage_form == "spine-sampled-v1"
    assert spine.coverage.done is True
    assert spine.ranked_groups == (("a",), ("b",), ("c",), ("d",))
    assert spine.per_item_wins == {"a": 4, "b": 4, "c": 2, "d": 0}
    assert spine.per_item_losses == {"a": 0, "b": 2, "c": 4, "d": 4}
    # The re-scoped universe at the datum: the five demanded pairs counted,
    # the waived (a, d) ABSENT from the coverage's own maps.
    assert spine.coverage.pair_counts == {_AB_PAIR: 2, _AC_PAIR: 2, _BC_PAIR: 2, _BD_PAIR: 2, _CD_PAIR: 2}
    assert set(spine.coverage.pair_class_counts) == {"a|b", "a|c", "b|c", "b|d", "c|d"}
    legacy = tally_votes(_manifest(["a", "b", "c", "d"]), _perfect_order_votes())
    # The additive law's proof at the emission: the six-key run's whole the
    # pre-pilot known answer byte-identical — the full schedule's twelve votes,
    # every pre-pilot field unchanged, "full-v1" the lone new byte.
    assert legacy.coverage_form == "full-v1"
    assert legacy.ranked_groups == (("a",), ("b",), ("c",), ("d",))
    assert legacy.per_item_wins == {"a": 6, "b": 4, "c": 2, "d": 0}
    assert legacy.per_item_losses == {"a": 0, "b": 2, "c": 4, "d": 6}
    assert legacy.algorithm_version == TALLY_ALGORITHM
    assert legacy.coverage.pair_counts == {
        _AB_PAIR: 2,
        _AC_PAIR: 2,
        _AD_PAIR: 2,
        _BC_PAIR: 2,
        _BD_PAIR: 2,
        _CD_PAIR: 2,
    }


def test_validator_catches_pathed_tie_carried() -> None:
    """A tie-carried pair the counted graph paths — the mis-classed arm's refusal, the pair named."""
    ids = ("a", "b", "c", "d")
    manifest = dataclasses.replace(
        _manifest(ids),
        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
    )
    # The crafted shape: the spine's (a, b) tie places b left of a (the tie ⇒
    # no-edge law), so b reaches nothing at the license-time graph — its two
    # unprobed pairs convert, never license: (b, c) rides a strict verdict
    # ("counted" — its record RE-ENTERING counting, the edge real at the
    # tally's own graph), (b, d) rides a counted 2-2 ("tie-carried", the
    # fourth class).
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
        _vote("VOTE-0004", _AD_PAIR, PREFER_A),
        _vote("VOTE-0005", _CD_PAIR, PREFER_A),
        _vote("VOTE-0006", _BC_PAIR, PREFER_A),
        _vote("VOTE-0007", _BD_PAIR, PREFER_A),
        _vote("VOTE-0008", _BD_PAIR, PREFER_B, comparator_class="llm"),
    )
    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
    vote_dicts = [
        {
            "vote_id": record.vote_id,
            "run_id": record.run_id,
            "pair": (record.pair.item_a, record.pair.item_b),
            "winner": record.winner,
            "comparator_id": record.comparator_id,
            "comparator_class": record.comparator_class,
            "supersedes": record.supersedes,
        }
        for record in votes
    ]
    derived = derive(frozenset(ids), 7, policy, vote_dicts)
    assert derived.license_classes[("b", "c")] == "counted"
    assert derived.license_classes[("b", "d")] == "tie-carried"
    assert "closure-licensed" not in set(derived.license_classes.values())
    # The bidirectional arm's catch: the converted (b, c) edge paths b to d
    # at the chain direction — the emission may not mark (b, d)
    # "indistinguishable" while the counted graph carries its precedence.
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, votes)
    assert exc_info.value.expected == (
        "every closure-licensed pair pathed in the counted graph and no tie-carried pair pathed "
        "(the license's assertion direction — the chain-earlier reaches the chain-later)"
    )
    assert exc_info.value.found == "mis-classed tie-carried pairs (pathed): (b, d)"
    assert exc_info.value.next_action == "a validator failure is a derivation bug — never cured by voting"


def test_validator_demand_assertion_direction() -> None:
    """The demand at the chain's order — the id-inverted license passes where the old canonical bytes refused."""
    ids = ("a", "b", "c", "d", "e")
    manifest = dataclasses.replace(
        _manifest(ids),
        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
    )
    # The (w12, w13)-shaped case: every record unanimous for the canonical
    # pair's lex-later item — the chain settles fully inverted (e, d, c, b, a),
    # the never-probed (a, e) licensed at the CHAIN direction (the chain-earlier
    # e reaching a over the probes' counted edges) while its canonical
    # id-sorted form reads (a, e) — a's reach a alone; the seed-7 s=1 draw takes
    # (a, d), (a, e) surviving closure-licensed, its own unanimous record
    # (e beats a, both classes) carried in the log, waived at the count.
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_B),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, PREFER_B),
        _vote("VOTE-0004", _AC_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0005", _AD_PAIR, PREFER_B),
        _vote("VOTE-0006", _AD_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0007", Pair(item_a="a", item_b="e"), PREFER_B),
        _vote("VOTE-0008", Pair(item_a="a", item_b="e"), PREFER_B, comparator_class="llm"),
        _vote("VOTE-0009", _BC_PAIR, PREFER_B),
        _vote("VOTE-0010", _BC_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0011", _BD_PAIR, PREFER_B),
        _vote("VOTE-0012", _BD_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0013", Pair(item_a="b", item_b="e"), PREFER_B),
        _vote("VOTE-0014", Pair(item_a="b", item_b="e"), PREFER_B, comparator_class="llm"),
        _vote("VOTE-0015", _CD_PAIR, PREFER_B),
        _vote("VOTE-0016", _CD_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0017", Pair(item_a="c", item_b="e"), PREFER_B),
        _vote("VOTE-0018", Pair(item_a="c", item_b="e"), PREFER_B, comparator_class="llm"),
        _vote("VOTE-0019", Pair(item_a="d", item_b="e"), PREFER_B),
        _vote("VOTE-0020", Pair(item_a="d", item_b="e"), PREFER_B, comparator_class="llm"),
    )
    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
    vote_dicts = [
        {
            "vote_id": record.vote_id,
            "run_id": record.run_id,
            "pair": (record.pair.item_a, record.pair.item_b),
            "winner": record.winner,
            "comparator_id": record.comparator_id,
            "comparator_class": record.comparator_class,
            "supersedes": record.supersedes,
        }
        for record in votes
    ]
    derived = derive(frozenset(ids), 7, policy, vote_dicts)
    assert derived.chain == ("e", "d", "c", "b", "a")
    assert derived.license_classes[("a", "e")] == "closure-licensed"
    assert derived.license_classes[("a", "d")] == "verify-sampled"
    assert derived.re_asks == ()
    # THE GATE PASSES at the assertion's direction — the chain-earlier e's
    # counted path to a real; the OLD canonical demand (a reaches e) would
    # have refused on these same bytes: a's zero counted wins leave its
    # reach a alone, the licensed pair's unanimous record waived, never
    # counted.
    result = tally_votes(manifest, votes)
    assert result.coverage.done is True
    assert result.ranked_groups == (("e",), ("d",), ("c",), ("b",), ("a",))
    assert result.per_item_wins["a"] == 0
    # The unanimous record carried in the log, never counted (the waiver) —
    # the licensed pair absent from the coverage's own maps.
    assert Pair(item_a="a", item_b="e") not in result.coverage.pair_counts


def test_emission_marks_tie_carried_pairs() -> None:
    """The tie-carried marking rides the additive datum — the groups native, the legacy emission's field empty."""
    ids = ("a", "b", "c", "d")
    manifest = dataclasses.replace(
        _manifest(ids),
        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
    )
    # The crafted shape: the (a, b) probe's counted 1-1 tie places b left of
    # a (the tie ⇒ no-edge law) and b's every pair rides a 1-1 split — no
    # strict verdict leaves b, its two unprobed pairs convert "tie-carried"
    # (the record's own "indistinguishable"), both unpathed at the chain
    # direction, the validator's arms green.
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
        _vote("VOTE-0004", _AC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0005", _AD_PAIR, PREFER_A),
        _vote("VOTE-0006", _AD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0007", _CD_PAIR, PREFER_A),
        _vote("VOTE-0008", _CD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0009", _BC_PAIR, PREFER_A),
        _vote("VOTE-0010", _BC_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0011", _BD_PAIR, PREFER_A),
        _vote("VOTE-0012", _BD_PAIR, PREFER_B, comparator_class="llm"),
    )
    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
    vote_dicts = [
        {
            "vote_id": record.vote_id,
            "run_id": record.run_id,
            "pair": (record.pair.item_a, record.pair.item_b),
            "winner": record.winner,
            "comparator_id": record.comparator_id,
            "comparator_class": record.comparator_class,
            "supersedes": record.supersedes,
        }
        for record in votes
    ]
    derived = derive(frozenset(ids), 7, policy, vote_dicts)
    assert derived.chain == ("b", "a", "c", "d")
    assert derived.license_classes[("b", "c")] == "tie-carried"
    assert derived.license_classes[("b", "d")] == "tie-carried"
    assert "closure-licensed" not in set(derived.license_classes.values())
    result = tally_votes(manifest, votes)
    assert result.coverage_form == "spine-sampled-v1"
    # The marking's datum: the marked pairs canonical id-sorted within, the
    # list id-sorted — each pair counted at the record, its scoped verdict
    # the 1-1 "indistinguishable" (tied ON EVIDENCE — distinct from a bare
    # score-tie never asked).
    assert result.tie_carried == (("b", "c"), ("b", "d"))
    # The native form UNCHANGED — the marking rides the datum, never an
    # imposed group: (b, c) marked yet sitting INSIDE one equal-score run
    # (the symmetric 3/3 contributions equal scores), (b, d) marked and
    # split across groups.
    assert result.ranked_groups == (("a",), ("b", "c"), ("d",))
    assert result.per_item_wins == {"a": 5, "b": 3, "c": 3, "d": 1}
    assert result.per_item_losses == {"a": 1, "b": 3, "c": 3, "d": 5}
    assert result.coverage.done is True
    legacy = tally_votes(_manifest(ids), votes)
    # The legacy emission's field EMPTY — the same twelve records at the
    # full-v1 form mark NOTHING, every native field byte-identical: the
    # marking additive, the lone difference the empty datum.
    assert legacy.coverage_form == "full-v1"
    assert legacy.tie_carried == ()
    assert legacy.ranked_groups == result.ranked_groups
    assert legacy.per_item_wins == result.per_item_wins
    assert legacy.per_item_losses == result.per_item_losses


def test_converted_records_recounted() -> None:
    """The converted pairs' records re-enter counting — the coverage's datum maps carry them at full weight."""
    ids = ("a", "b", "c", "d")
    manifest = dataclasses.replace(
        _manifest(ids),
        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
    )
    # The crafted shape: the (a, b) probe rides a counted 1-1 — the tie ⇒
    # no-edge law leaves b edge-less at the license-time graph — and d's
    # strict win over c places d left of it, the chain settling
    # (b, a, d, c): b's two unprobed pairs NEVER path, never license, and
    # enter the ask-set instead — (b, c) at a strict scoped verdict (the
    # conversion's "counted", its record already carried), (b, d) at a
    # counted 1-1 ("tie-carried", the fourth class), both riding re_asks
    # with their four records carried in the log. The pre-cure law
    # licensed both and waived their records (the record-override); the
    # re-scoped expected universe recounts them.
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
        _vote("VOTE-0004", _AC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0005", _AD_PAIR, PREFER_A),
        _vote("VOTE-0006", _AD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0007", _CD_PAIR, PREFER_B),
        _vote("VOTE-0008", _CD_PAIR, PREFER_B, comparator_class="llm"),
        _vote("VOTE-0009", _BC_PAIR, PREFER_A),
        _vote("VOTE-0010", _BC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0011", _BD_PAIR, PREFER_A),
        _vote("VOTE-0012", _BD_PAIR, PREFER_B, comparator_class="llm"),
    )
    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
    vote_dicts = [
        {
            "vote_id": record.vote_id,
            "run_id": record.run_id,
            "pair": (record.pair.item_a, record.pair.item_b),
            "winner": record.winner,
            "comparator_id": record.comparator_id,
            "comparator_class": record.comparator_class,
            "supersedes": record.supersedes,
        }
        for record in votes
    ]
    derived = derive(frozenset(ids), 7, policy, vote_dicts)
    assert derived.chain == ("b", "a", "d", "c")
    assert derived.ask_order == (("a", "b"), ("a", "c"), ("a", "d"), ("c", "d"))
    assert derived.re_asks == (("b", "c"), ("b", "d"))
    assert derived.license_classes[("b", "c")] == "counted"
    assert derived.license_classes[("b", "d")] == "tie-carried"
    assert derived.sampled == frozenset()
    assert "closure-licensed" not in set(derived.license_classes.values())
    # THE RECOUNT AT THE DATUM (the record-override cured): the two
    # converted pairs sit INSIDE the expected universe — their four
    # records counted at full weighted 2, both classes carried — nothing
    # licensed, nothing waived: the coverage's own maps the whole
    # six-pair universe.
    result = tally_votes(manifest, votes)
    assert result.coverage_form == "spine-sampled-v1"
    assert result.coverage.done is True
    assert result.coverage.pair_counts == {
        _AB_PAIR: 2,
        _AC_PAIR: 2,
        _AD_PAIR: 2,
        _BC_PAIR: 2,
        _BD_PAIR: 2,
        _CD_PAIR: 2,
    }
    assert result.coverage.pair_class_counts == {
        "a|b": {"human": 1, "llm": 1},
        "a|c": {"human": 1, "llm": 1},
        "a|d": {"human": 1, "llm": 1},
        "b|c": {"human": 1, "llm": 1},
        "b|d": {"human": 1, "llm": 1},
        "c|d": {"human": 1, "llm": 1},
    }
    # The marked pair's recount honest — the 1-1's two opposite verdicts
    # the symmetric contributions (one win and one loss each), never a
    # TIE verdict: the tie_carried pair counted at the record, inside
    # the datum maps above.
    assert result.tie_carried == (("b", "d"),)
    assert result.per_item_ties == {"a": 0, "b": 0, "c": 0, "d": 0}
    # The strict converted verdict's real edges at the score layer: b's
    # two (b, c) wins and c's six losses recounted, c ranked last — the
    # recount the score's own input.
    assert result.per_item_wins == {"a": 5, "b": 4, "c": 0, "d": 3}
    assert result.per_item_losses == {"a": 1, "b": 2, "c": 6, "d": 3}
    assert result.ranked_groups == (("a",), ("b",), ("d",), ("c",))


def test_reduced_tally_emits_at_tie_structure() -> None:
    """The end-to-end cure at a RUN-0008-shaped miniature — the reduced tally emits where the old form refused."""
    ids = ("a", "b", "c", "d", "e")
    manifest = dataclasses.replace(
        _manifest(ids),
        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
    )
    # The RUN-0008-shaped miniature, whole: the spine settles (a, c, e, b, d)
    # at seven probes — (a, b), (b, c), (a, c), (c, d), (b, d), (b, e),
    # (c, e) — the counted 1-1s (b, c) and (b, e) tie-placing c and e left
    # of b, neither 1-1 contributing a license-time edge (the tie ⇒
    # no-edge law). That graph paths (a, d) and (a, e), the seed-7 s=1
    # draw sampling (a, d) (verify-sampled, its agreeing record recounted)
    # while (a, e) stays closure-licensed (its unanimous record waived —
    # the waiver covers the closure-licensed class ALONE). The
    # never-probed (d, e) — e's license-graph reach e alone, no strict
    # verdict leaving it — never licenses and converts "tie-carried" (the
    # record's own "indistinguishable"), riding re_asks. The pre-cure law
    # licensed the unpathed pair and waived its record — a dressed license
    # the old form refused; the cure converts it into the ask-set and the
    # tally EMITS.
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
        _vote("VOTE-0004", _AC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0005", _BD_PAIR, PREFER_A),
        _vote("VOTE-0006", _BD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0007", _CD_PAIR, PREFER_A),
        _vote("VOTE-0008", _CD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0009", Pair(item_a="c", item_b="e"), PREFER_A),
        _vote("VOTE-0010", Pair(item_a="c", item_b="e"), PREFER_A, comparator_class="llm"),
        _vote("VOTE-0011", _AD_PAIR, PREFER_A),
        _vote("VOTE-0012", _AD_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0013", Pair(item_a="a", item_b="e"), PREFER_A),
        _vote("VOTE-0014", Pair(item_a="a", item_b="e"), PREFER_A, comparator_class="llm"),
        _vote("VOTE-0015", _BC_PAIR, PREFER_B),
        _vote("VOTE-0016", _BC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0017", Pair(item_a="b", item_b="e"), PREFER_B),
        _vote("VOTE-0018", Pair(item_a="b", item_b="e"), PREFER_A, comparator_class="llm"),
        _vote("VOTE-0019", Pair(item_a="d", item_b="e"), PREFER_A),
        _vote("VOTE-0020", Pair(item_a="d", item_b="e"), PREFER_B, comparator_class="llm"),
    )
    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
    vote_dicts = [
        {
            "vote_id": record.vote_id,
            "run_id": record.run_id,
            "pair": (record.pair.item_a, record.pair.item_b),
            "winner": record.winner,
            "comparator_id": record.comparator_id,
            "comparator_class": record.comparator_class,
            "supersedes": record.supersedes,
        }
        for record in votes
    ]
    derived = derive(frozenset(ids), 7, policy, vote_dicts)
    assert derived.chain == ("a", "c", "e", "b", "d")
    assert derived.ask_order == (("a", "b"), ("b", "c"), ("a", "c"), ("c", "d"), ("b", "d"), ("b", "e"), ("c", "e"))
    assert derived.license_classes[("a", "e")] == "closure-licensed"
    assert derived.license_classes[("a", "d")] == "verify-sampled"
    assert derived.license_classes[("b", "c")] == "counted"
    assert derived.license_classes[("b", "e")] == "counted"
    assert derived.license_classes[("c", "d")] == "counted"
    assert derived.license_classes[("d", "e")] == "tie-carried"
    assert derived.sampled == frozenset({("a", "d")})
    assert derived.re_asks == (("d", "e"),)
    # THE EMISSION — the reduced tally emits whole where the pre-cure law
    # refused: the closure-licensed (a, e) pathed at the chain direction
    # (arm i green), the tie-carried pair unpathed (arm ii green).
    result = tally_votes(manifest, votes)
    assert result.coverage_form == "spine-sampled-v1"
    assert result.coverage.done is True
    assert result.tie_carried == (("d", "e"),)
    # The closure-licensed pair's record WAIVED — the waiver's re-scoped
    # law — never inside the coverage's own counts.
    assert Pair(item_a="a", item_b="e") not in result.coverage.pair_counts
    assert result.coverage.pair_counts == {
        _AB_PAIR: 2,
        _AC_PAIR: 2,
        _AD_PAIR: 2,
        _BC_PAIR: 2,
        _BD_PAIR: 2,
        Pair(item_a="b", item_b="e"): 2,
        _CD_PAIR: 2,
        Pair(item_a="c", item_b="e"): 2,
        Pair(item_a="d", item_b="e"): 2,
    }
    assert result.per_item_wins == {"a": 6, "b": 4, "c": 5, "d": 1, "e": 2}
    assert result.per_item_losses == {"a": 0, "b": 4, "c": 3, "d": 7, "e": 4}
    assert result.per_item_ties == {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0}
    assert result.ranked_groups == (("a",), ("c",), ("b",), ("e",), ("d",))
    assert result.coverage.cycle == ()


def test_solo_run_gate_green_at_one_vote() -> None:
    """A ["human"] run at quorum 1: one vote per pair — tally DONE, the datum + stamps byte-shaped."""
    manifest = dataclasses.replace(_manifest(["a", "b", "c"]), judge_classes=("human",))
    votes = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AC_PAIR, PREFER_A),
        _vote("VOTE-0003", _BC_PAIR, TIE),
    )
    result = tally_votes(manifest, votes)
    # The gate GREEN at one vote per pair — the declared set ("human",) satisfied alone.
    assert result.coverage.done is True
    assert result.coverage.pair_counts == {_AB_PAIR: 1, _AC_PAIR: 1, _BC_PAIR: 1}
    # The datum — the vocabulary-keyed rollup, the llm 0 never affecting the declared difference.
    assert result.coverage.pair_class_counts == {
        "a|b": {"human": 1, "llm": 0},
        "a|c": {"human": 1, "llm": 0},
        "b|c": {"human": 1, "llm": 0},
    }
    # The stamps — TALLY_ALGORITHM cited, the legacy lane's coverage_form.
    assert result.algorithm_version == TALLY_ALGORITHM
    assert result.coverage_form == "full-v1"
    assert result.ranked_groups == (("a",), ("b", "c"))
    assert result.per_item_wins == {"a": 2, "b": 0, "c": 0}
    assert result.per_item_losses == {"a": 0, "b": 1, "c": 1}
    assert result.per_item_ties == {"a": 0, "b": 1, "c": 1}


def test_preview_votes_the_gate_bypassed() -> None:
    """The incomplete run previews with the provisional stamp; tally_votes still refuses — the gate whole."""
    manifest = _manifest(["a", "b", "c"])
    incomplete = (
        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
        _vote("VOTE-0002", _AC_PAIR, PREFER_A),
        _vote("VOTE-0003", _BC_PAIR, TIE),
    )
    preview = preview_votes(manifest, incomplete)
    # The ranked-so-far over the votes that exist + the run's wants, honestly stamped.
    assert preview.ranked_groups == (("a",), ("b", "c"))
    assert preview.provisional is True
    assert preview.wanted_classes == ("llm",)
    assert preview.pairs_waiting == 3
    assert preview.algorithm_version == TALLY_ALGORITHM
    # The complete run — the wants cleared, the same ranking, provisional False.
    complete = (
        *incomplete,
        _vote("VOTE-0004", _AB_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0005", _AC_PAIR, PREFER_A, comparator_class="llm"),
        _vote("VOTE-0006", _BC_PAIR, TIE, comparator_class="llm"),
    )
    done = preview_votes(manifest, complete)
    assert done.provisional is False
    assert done.pairs_waiting == 0
    assert done.wanted_classes == ()
    assert done.ranked_groups == (("a",), ("b", "c"))
    # THE FINAL LANE NEVER BYPASSED — tally_votes still refuses the incomplete run.
    with pytest.raises(TallyRefusedError) as exc_info:
        tally_votes(manifest, incomplete)
    assert exc_info.value.found == (
        "uncorroborated pairs: (a, b) missing llm, (a, c) missing llm, (b, c) missing llm"
    )
