# Copyright (C) 2026 Mark Losey. All rights reserved.
"""The derivation unit's tests — the pure function's arcs (pilot.md §5).

Purpose: the derivation module's arcs — the pure function's laws: the
deterministic replay (the same inputs twice, the equal schedule), the
set-keyed law (the manifest order never a verdict), the spine's ask
counts (n=4 exactly 5, n=13 exactly 37 — the binary-insertion worst
case at the crafted consistent verdict streams).
Refuses when: N/A — a test module.
Re-run: pytest tests/test_derivation.py.
Touches: nothing — the synthetic logs inline.
Provenance: the decision-optimization effort, packet build/pilot.
"""

from collections.abc import Sequence
from itertools import combinations

from prioritree.derivation import AskPolicy, DerivedSchedule, derive, served_subset_declared


def _log(pairs_and_verdicts: Sequence[tuple[tuple[str, str], str]]) -> list[dict[str, object]]:
    """Log the synthetic vote-log records — the votes.py-shaped dicts the arcs share.

    Purpose: build the synthetic vote records inline — one record per
    (pair, verdict) carry, the votes.py field shape (vote_id, run_id,
    pair, winner, comparator_id, comparator_class, notes, supersedes)
    exactly as derivation's _counted_majority reads them: the pair
    canonical, the winner the positional verdict, the supersedes None,
    the vote_id mint-order unique per record.
    Refuses when: never — a test builder; the arcs assert, never gate.
    Re-run: deterministic — the mint order the input's own order.
    Touches: nothing — the records live in memory alone.
    Provenance: the decision-optimization effort, packet build/pilot.
    """
    return [
        {
            "vote_id": f"VOTE-{position:04d}",
            "run_id": "synthetic",
            "pair": pair,
            "winner": verdict,
            "comparator_id": f"comparator-{position:04d}",
            "comparator_class": "human",
            "notes": None,
            "supersedes": None,
        }
        for position, (pair, verdict) in enumerate(pairs_and_verdicts, start=1)
    ]


def test_derive_is_deterministic() -> None:
    """The same (ids, seed, policy, vote_log) twice — the equal DerivedSchedule."""
    ids = frozenset({"a", "b", "c", "d"})
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("a", "b", "c", "d"),
    )
    vote_log = _log([
        (("a", "b"), "prefer-b"),
        (("a", "c"), "prefer-b"),
        (("b", "c"), "prefer-b"),
        (("b", "d"), "prefer-b"),
        (("c", "d"), "prefer-b"),
    ])
    first: DerivedSchedule = derive(ids, 7, policy, vote_log)
    second: DerivedSchedule = derive(ids, 7, policy, vote_log)
    assert first == second


def test_derive_is_set_keyed() -> None:
    """The same id SET at two manifest orders — the same class and sample SETS."""
    ids = frozenset({"a", "b", "c", "d"})
    forward = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("a", "b", "c", "d"),
    )
    reverse = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("d", "c", "b", "a"),
    )
    vote_log = _log([
        (("a", "b"), "prefer-b"),
        (("a", "c"), "prefer-b"),
        (("b", "c"), "prefer-b"),
        (("b", "d"), "prefer-b"),
        (("c", "d"), "prefer-b"),
    ])
    first = derive(ids, 7, forward, vote_log)
    second = derive(ids, 7, reverse, vote_log)
    # the ask_order may differ — the SETS never
    assert set(first.ask_order) == set(second.ask_order)
    assert first.license_classes == second.license_classes
    assert first.sampled == second.sampled


def test_spine_ask_count_n4() -> None:
    """n=4 at the consistent log — exactly 5 spine asks (1 + 2 + 2)."""
    ids = frozenset({"a", "b", "c", "d"})
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("a", "b", "c", "d"),
    )
    # the known chain d > c > b > a (every probe's new item the winner,
    # every binary search its full depth): 0 + 1 + 2 + 2 = 5 asks exactly
    vote_log = _log([
        (("a", "b"), "prefer-b"),
        (("a", "c"), "prefer-b"),
        (("b", "c"), "prefer-b"),
        (("b", "d"), "prefer-b"),
        (("c", "d"), "prefer-b"),
    ])
    schedule = derive(ids, 7, policy, vote_log)
    assert len(schedule.ask_order) == 5


def test_spine_ask_count_n13() -> None:
    """n=13 at the consistent log — exactly 37 spine asks (the worst case)."""
    ids = frozenset(f"i{number:02d}" for number in range(1, 14))
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=10,
        seed=11,
        manifest_order=tuple(sorted(ids)),
    )
    # the same adversarial truth at the lived n: every canonical pair's
    # lex-later item the stronger (prefer-b) — the chain settles to the
    # reverse-sorted order, every insertion its full depth, the sum
    # ceil(log2(k)) over k = 2..13 exactly 37
    vote_log = _log([(pair, "prefer-b") for pair in combinations(sorted(ids), 2)])
    schedule = derive(ids, 11, policy, vote_log)
    assert len(schedule.ask_order) == 37


def test_sample_draw_seed_reproducible() -> None:
    """The same seed the same sampled set; a different seed a different draw over the same licensed set."""
    ids = frozenset({"a", "b", "c", "d"})
    # the shallow chain a > b > c > d (every probe the settled item's win): 4 spine
    # asks, the licensed skips exactly {("a", "c"), ("a", "d")} — the licensed set
    # the seed never touches, stable at both seeds
    vote_log = _log([
        (("a", "b"), "prefer-a"),
        (("b", "c"), "prefer-a"),
        (("b", "d"), "prefer-a"),
        (("c", "d"), "prefer-a"),
    ])
    licensed = {("a", "c"), ("a", "d")}
    seed_seven = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("a", "b", "c", "d"),
    )
    seed_eight = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=8,
        manifest_order=("a", "b", "c", "d"),
    )
    first = derive(ids, 7, seed_seven, vote_log)
    second = derive(ids, 7, seed_seven, vote_log)
    third = derive(ids, 8, seed_eight, vote_log)
    # the same seed — the same sampled set (the draw's replay law)
    assert first.sampled == second.sampled
    # a different seed — a different draw over the same licensed set
    assert first.sampled != third.sampled
    assert first.sampled <= licensed
    assert third.sampled <= licensed


def test_contradiction_withdraws_cluster() -> None:
    """A sampled pair's unanimous opposite verdict — the poisoned cluster withdrawn, never silent."""
    ids = frozenset({"a", "b", "c", "d"})
    # the spine's truth a > b > c > d (4 asks) puts item-a ("a") above
    # item-b ("c") at the licensed skip ("a", "c"); the sampled pair's counted
    # votes say the opposite UNANIMOUSLY — both classes, one winner ("c")
    vote_log = _log([
        (("a", "b"), "prefer-a"),
        (("b", "c"), "prefer-a"),
        (("b", "d"), "prefer-a"),
        (("c", "d"), "prefer-a"),
        (("a", "c"), "prefer-b"),
    ])
    vote_log.append(
        {
            "vote_id": "VOTE-9001",
            "run_id": "synthetic",
            "pair": ("a", "c"),
            "winner": "prefer-b",
            "comparator_id": "llm-judge",
            "comparator_class": "llm",
            "notes": None,
            "supersedes": None,
        },
    )
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("a", "b", "c", "d"),
    )
    schedule = derive(ids, 7, policy, vote_log)
    # seed 7 draws ("a", "c") — the verify-sample carrying the contradiction
    assert schedule.license_classes[("a", "c")] == "verify-sampled"
    # the poisoned cluster: ("a", "d")'s closure path crosses the contradicted
    # pair — withdrawn, the affected pair in re_asks, its license re-classified
    assert schedule.re_asks == (("a", "d"),)
    assert schedule.license_classes[("a", "d")] == "counted"
    # the contradiction reported honestly: a withdrawal, never a split — the
    # verdict unanimous, the sampled pair itself never re-entered
    assert schedule.split_cells == ()
    assert ("a", "c") not in schedule.re_asks


def test_counted_never_reasked() -> None:
    """The counted pairs never re-asked — asks + re-asks cap at the C(n, 2) floor-min."""
    ids = frozenset({"a", "b", "c", "d"})
    # the withdrawing fixture (the cluster's one pair re-entering the ask-set):
    # the counted set and the re_asks list carry the cap's every side at n=4
    vote_log = _log([
        (("a", "b"), "prefer-a"),
        (("b", "c"), "prefer-a"),
        (("b", "d"), "prefer-a"),
        (("c", "d"), "prefer-a"),
        (("a", "c"), "prefer-b"),
    ])
    vote_log.append(
        {
            "vote_id": "VOTE-9001",
            "run_id": "synthetic",
            "pair": ("a", "c"),
            "winner": "prefer-b",
            "comparator_id": "llm-judge",
            "comparator_class": "llm",
            "notes": None,
            "supersedes": None,
        },
    )
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("a", "b", "c", "d"),
    )
    schedule = derive(ids, 7, policy, vote_log)
    # the counted set (the spine's asked pairs) and the re_asks list disjoint
    assert set(schedule.ask_order).isdisjoint(schedule.re_asks)
    # the sampled contradicting pair itself never re-entered
    assert schedule.sampled.isdisjoint(schedule.re_asks)
    # the re-entering pairs sit inside the declared universe — the cap's floor
    assert served_subset_declared(schedule, ids)
    # the floor-min form: asks + re-asks never exceed the full pair universe
    assert len(schedule.ask_order) + len(schedule.re_asks) <= 4 * 3 // 2


def test_license_law_converts_unpathed_pairs() -> None:
    """A probe tie — unprobed unpathed pairs ride re_asks class "counted", pathed pairs licensed, partition whole."""
    ids = frozenset({"a", "b", "c", "d", "e"})
    # the tie probe (a, d) — one vote each way — places d LEFT of a and
    # contributes NO edge: the chain settles [c, d, a, e, b] (7 spine asks);
    # the unprobed pairs (b, d) and (d, e) are unpathed (reach(d) = {d}),
    # (c, e) pathed at c → … → e — the tie ⇒ no-edge law's downstream cost
    vote_log = _log([
        (("a", "b"), "prefer-a"),
        (("b", "c"), "prefer-b"),
        (("a", "c"), "prefer-b"),
        (("a", "d"), "prefer-a"),
        (("a", "d"), "prefer-b"),
        (("c", "d"), "prefer-a"),
        (("a", "e"), "prefer-a"),
        (("b", "e"), "prefer-b"),
    ])
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("a", "b", "c", "d", "e"),
    )
    schedule = derive(ids, 7, policy, vote_log)
    assert schedule.chain == ("c", "d", "a", "e", "b")
    # the unprobed unpathed pairs ride re_asks, class "counted" (no verdict
    # yet — the live ask owed), id-sorted canonically
    assert schedule.re_asks == (("b", "d"), ("d", "e"))
    assert schedule.license_classes[("b", "d")] == "counted"
    assert schedule.license_classes[("d", "e")] == "counted"
    # the pathed pair licensed (drawn into the verify-sample at s=1) — never re-entered
    assert schedule.license_classes[("c", "e")] == "verify-sampled"
    assert ("c", "e") not in schedule.re_asks
    # the partition whole: the non-licensed classes == ask_order | sampled | re_asks
    non_licensed = {
        pair
        for pair, kind in schedule.license_classes.items()
        if kind != "closure-licensed"
    }
    assert non_licensed == set(schedule.ask_order) | set(schedule.sampled) | set(schedule.re_asks)


def test_license_assertion_direction_chain_order() -> None:
    """An id-inverting chain — licensed pairs path at the CHAIN direction, the id-bias dead at the license's own act."""
    ids = frozenset({"a", "b", "c", "d", "e"})
    # every canonical pair's lex-later item the stronger — the chain settles
    # [e, d, c, b, a], fully id-inverted; the unprobed pairs (a, d) and
    # (a, e) are id-canonical "earlier a" but CHAIN-LATER — the license
    # asserts the chain-earlier (d, e) reaches the chain-later (a); the old
    # id-sorted demand (pair[0] reaches pair[1]) would have converted both
    vote_log = _log([(pair, "prefer-b") for pair in combinations(sorted(ids), 2)])
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=tuple(sorted(ids)),
    )
    schedule = derive(ids, 7, policy, vote_log)
    assert schedule.chain == ("e", "d", "c", "b", "a")
    # both id-inverted pairs licensed at the chain direction — none converted
    for pair in {("a", "d"), ("a", "e")}:
        assert schedule.license_classes[pair] in ("closure-licensed", "verify-sampled")
        assert pair not in schedule.re_asks
    assert schedule.re_asks == ()
    # the counted classes exactly the spine's asked probes — nothing re-entered
    non_licensed = {
        pair
        for pair, kind in schedule.license_classes.items()
        if kind in ("counted", "tie-carried")
    }
    assert non_licensed == set(schedule.ask_order)


def test_tie_carried_class_marks_record_ties() -> None:
    """The 11/4 split at the converted pairs — strict verdicts "counted", genuine counted 2-2 ties "tie-carried"."""
    ids = frozenset({"a", "b", "c", "d", "e"})
    # the license-converting shape plus converted-pair records: (b, d) a
    # strict scoped verdict (d wins) — class "counted"; (d, e) a counted
    # 2-2 tie (two votes each way) — the record's own "indistinguishable",
    # class "tie-carried", the fourth class
    vote_log = _log([
        (("a", "b"), "prefer-a"),
        (("b", "c"), "prefer-b"),
        (("a", "c"), "prefer-b"),
        (("a", "d"), "prefer-a"),
        (("a", "d"), "prefer-b"),
        (("c", "d"), "prefer-a"),
        (("a", "e"), "prefer-a"),
        (("b", "e"), "prefer-b"),
        (("b", "d"), "prefer-b"),
        (("d", "e"), "prefer-a"),
        (("d", "e"), "prefer-a"),
        (("d", "e"), "prefer-b"),
        (("d", "e"), "prefer-b"),
    ])
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=1,
        seed=7,
        manifest_order=("a", "b", "c", "d", "e"),
    )
    schedule = derive(ids, 7, policy, vote_log)
    # the strict converted pair "counted", the tied one "tie-carried"
    assert schedule.license_classes[("b", "d")] == "counted"
    assert schedule.license_classes[("d", "e")] == "tie-carried"
    # the class carries exactly the pairs whose records say indistinguishable
    tie_carried = {
        pair
        for pair, kind in schedule.license_classes.items()
        if kind == "tie-carried"
    }
    assert tie_carried == {("d", "e")}
    # both converted classes ride re_asks — the ask-set's re-entry carrier
    assert schedule.re_asks == (("b", "d"), ("d", "e"))


def test_draw_pool_excludes_converted_pairs() -> None:
    """The s-draw's pool the pathed licensed alone — the converted pairs never drawn."""
    ids = frozenset({"a", "b", "c", "d", "e"})
    # the probe-tie shape: exactly one pathed licensed pair (c, e) and two
    # converted pairs (b, d), (d, e) — the pool the licensed alone, so even
    # s=10 (every licensed pair drawn) never touches the converted class
    vote_log = _log([
        (("a", "b"), "prefer-a"),
        (("b", "c"), "prefer-b"),
        (("a", "c"), "prefer-b"),
        (("a", "d"), "prefer-a"),
        (("a", "d"), "prefer-b"),
        (("c", "d"), "prefer-a"),
        (("a", "e"), "prefer-a"),
        (("b", "e"), "prefer-b"),
    ])
    policy = AskPolicy(
        kind="binary-insertion-spine",
        s=10,
        seed=7,
        manifest_order=("a", "b", "c", "d", "e"),
    )
    schedule = derive(ids, 7, policy, vote_log)
    # the pool's size at the crafted shape: one licensed pair — drawn whole
    assert schedule.sampled == frozenset({("c", "e")})
    assert schedule.license_classes[("c", "e")] == "verify-sampled"
    # the converted pairs never drawn — the draw's pool the licensed alone
    assert schedule.sampled.isdisjoint(schedule.re_asks)
    assert schedule.re_asks == (("b", "d"), ("d", "e"))
