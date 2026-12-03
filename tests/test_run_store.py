# Copyright (C) 2026 Mark Losey. All rights reserved.
"""The run-store unit's edge tests — the ten named edges (run-store-brief §5).

The six grown by the probe era's four: the swapped presentation's round
trip, the legacy lines' clean canonical default, the swapped line without
the field refused, the presentation field's contradictions refused.
"""

from __future__ import annotations

import json
from typing import TYPE_CHECKING, Any

import pytest

from prioritree.registry import OperatorDeclaration
from prioritree.run_store import Persist, StoreRefusedError
from prioritree.scheduler import Pair
from prioritree.votes import VotesRefusedError

if TYPE_CHECKING:
    from pathlib import Path

    from prioritree.votes import VoteRecord

# The payload every run shares — three items, the three-pair universe (content-in-configuration).
ITEMS: tuple[tuple[str, str], ...] = (("a", "one"), ("b", "two"), ("c", "three"))


def _declaration() -> OperatorDeclaration:
    """Build a well-formed operator declaration (the landed suites' own form)."""
    return OperatorDeclaration(id="op-1", question="Which matters more?")


def _register(store_home: Path) -> Persist:
    """Register the three-item run at a tmp home — the manifest line, no votes yet."""
    return Persist.register(store_home, ITEMS, operator=_declaration())


def _clock_free(record: VoteRecord) -> tuple[object, ...]:
    """Return the record's seven clock-free cast fields — the stamps' exclusion, by construction."""
    return (
        record.run_id,
        record.pair,
        record.winner,
        record.comparator_id,
        record.comparator_class,
        record.notes,
        record.supersedes,
    )


def test_round_trip_clock_free_surface_equal(tmp_path: Path) -> None:
    """Register + seven casts (mixed classes, one correction, the corroborating twins).

    → fresh load → the §3 surface equal, stamps excluded.
    """
    store_home = tmp_path / "runs"
    store = _register(store_home)
    store.cast(("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    store.cast(("a", "c"), "prefer-b", comparator_id="y", comparator_class="llm")
    store.cast(("b", "c"), "tie", comparator_id="z", comparator_class="human")
    store.cast(("a", "b"), "prefer-b", comparator_id="x", comparator_class="human", supersedes="VOTE-0001")
    store.cast(("a", "b"), "prefer-a", comparator_id="y", comparator_class="llm")
    store.cast(("a", "c"), "prefer-b", comparator_id="z", comparator_class="human")
    store.cast(("b", "c"), "tie", comparator_id="w", comparator_class="llm")
    before = store.census()
    before_rank = store.rank()
    reloaded = Persist.load(store_home, store.run_id)
    after = reloaded.census()
    # The census MAPS byte-equal (the manifest's value fields ride the universe's pair keys and the tally below).
    assert after.per_pair_counts == before.per_pair_counts
    assert after.per_item_counts == before.per_item_counts
    # The vote IDS re-mint exactly — every supersedes link and the tally's exclusion set survive the trip.
    assert [record.vote_id for record in after.vote_log] == [record.vote_id for record in before.vote_log]
    # The seven cast fields per record, clock-free by construction.
    for pre, post in zip(before.vote_log, after.vote_log, strict=True):
        assert _clock_free(post) == _clock_free(pre)
        # THE HONESTY PIN — recorded_at is the named divergence (re-minted at each re-cast): a string
        # on both sides, never asserted equal; registered_at likewise carried, never compared.
        assert isinstance(pre.recorded_at, str)
        assert isinstance(post.recorded_at, str)
    # The TallyResult WHOLE — ranked_groups and every clock-free field (tally_votes consumes no stamp).
    assert reloaded.rank() == before_rank
    # The external id — the file's stem, unchanged by construction.
    assert reloaded.run_id == store.run_id


def _corrupt_entries(entries: list[dict[str, Any]], case: str) -> None:
    """Mutate the parsed entries per the corruption case — the record-level triggers."""
    if case == "missing_field":
        del entries[1]["comparator_id"]
    elif case == "quorum_string":
        entries[0]["quorum"] = "1"
    elif case == "winner_outside":
        entries[1]["winner"] = "abstain"
    elif case == "class_outside":
        entries[1]["comparator_class"] = "robot"
    elif case == "pair_outside":
        entries[1]["pair"] = ["a", "zz"]
    elif case == "orphan_supersedes":
        entries[1]["supersedes"] = "VOTE-0009"
    elif case == "id_sequence":
        entries[2]["vote_id"] = "VOTE-0003"
    elif case == "duplicate_manifest":
        entries.append(dict(entries[0]))


def _corrupt_run_file(run_file: Path, raw: str, case: str) -> None:
    """Mutate the run file per the corruption case — the §4 trigger's bytes."""
    if case == "garbage_line":
        text_lines = raw.splitlines()
        text_lines[1] = "{ this is not json"
        run_file.write_text("\n".join(text_lines) + "\n")
    elif case == "truncated_tail":
        run_file.write_text(raw[:-1])
    else:
        entries: list[dict[str, Any]] = [json.loads(line) for line in raw.splitlines()]
        _corrupt_entries(entries, case)
        run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))


@pytest.mark.parametrize(
    "case",
    [
        "garbage_line",
        "truncated_tail",
        "missing_field",
        "quorum_string",
        "winner_outside",
        "class_outside",
        "pair_outside",
        "orphan_supersedes",
        "id_sequence",
        "duplicate_manifest",
        "missing_file",
    ],
)
def test_corrupt_file_refused_whole(tmp_path: Path, case: str) -> None:
    """Each §4 trigger refuses at load — three fields rendered, the container never constructed."""
    store_home = tmp_path / "runs"
    store = _register(store_home)
    store.cast(("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    store.cast(("a", "c"), "prefer-b", comparator_id="y", comparator_class="llm")
    if case == "missing_file":
        # The missing FILE — an unknown id: the home's live set rendered.
        with pytest.raises(StoreRefusedError) as info:
            Persist.load(store_home, "RUN-9999")
        message = str(info.value)
        assert "expected:" in message
        assert "found:" in message
        assert "next:" in message
        assert store.run_id in message
        return
    run_file = store_home / f"{store.run_id}.jsonl"
    raw = run_file.read_text()
    _corrupt_run_file(run_file, raw, case)
    # The refusal fires at load, before any re-cast — the partial load unrepresentable.
    with pytest.raises(StoreRefusedError) as info:
        Persist.load(store_home, store.run_id)
    message = str(info.value)
    assert "expected:" in message
    assert "found:" in message


def test_crash_tail_truncated_refused_clean_minus_tail_loads(tmp_path: Path) -> None:
    """The truncated tail refuses naming truncation; the clean file minus its tail loads whole and re-serves."""
    # The truncated last line — the crash mid-append, refused naming truncation.
    crashed_home = tmp_path / "runs"
    crashed = _register(crashed_home)
    crashed.cast(("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    crashed_file = crashed_home / f"{crashed.run_id}.jsonl"
    crashed_file.write_text(crashed_file.read_text()[:-1])
    with pytest.raises(StoreRefusedError) as info:
        Persist.load(crashed_home, crashed.run_id)
    assert "truncat" in str(info.value).lower()
    # The clean file minus its tail — the legit between-casts crash: the complete lines kept, the last
    # complete line REMOVED (the cast that never appended).
    clean_home = tmp_path / "runs-again"
    clean = _register(clean_home)
    clean.cast(("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    clean.cast(("a", "b"), "prefer-a", comparator_id="y", comparator_class="llm")
    clean.cast(("a", "c"), "prefer-b", comparator_id="y", comparator_class="human")
    clean.cast(("a", "c"), "prefer-b", comparator_id="z", comparator_class="llm")
    clean.cast(("b", "c"), "tie", comparator_id="z", comparator_class="human")
    clean_file = clean_home / f"{clean.run_id}.jsonl"
    clean_file.write_text("".join(clean_file.read_text().splitlines(keepends=True)[:-1]))
    reloaded = Persist.load(clean_home, clean.run_id)
    census = reloaded.census()
    assert len(census.vote_log) == 4  # the census reflects the FILE — the loss invisible, bounded at one cast
    assert reloaded.serve() == ("a", "b", 2)  # .serve re-serves the same pair as before the removal


def test_supersede_replay_correction_rides_the_trip(tmp_path: Path) -> None:
    """The correction rides the round-trip — re-minted target live, exclusion set matching, ranking equal."""
    store_home = tmp_path / "runs"
    store = _register(store_home)
    store.cast(("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    store.cast(("a", "b"), "prefer-b", comparator_id="x", comparator_class="human", supersedes="VOTE-0001")
    store.cast(("a", "c"), "prefer-b", comparator_id="y", comparator_class="llm")
    store.cast(("b", "c"), "prefer-a", comparator_id="z", comparator_class="human")
    store.cast(("a", "b"), "prefer-a", comparator_id="y", comparator_class="llm")
    store.cast(("a", "c"), "prefer-b", comparator_id="z", comparator_class="human")
    store.cast(("b", "c"), "tie", comparator_id="w", comparator_class="llm")
    before_rank = store.rank()
    reloaded = Persist.load(store_home, store.run_id)
    log = reloaded.census().vote_log
    # The pre-pass validated the EARLIER-line reference; the re-minted target live at the replayed re-cast.
    assert log[1].vote_id == "VOTE-0002"
    assert log[1].supersedes == "VOTE-0001"
    assert log[1].supersedes == log[0].vote_id
    # The tally's exclusion set matching — the original excluded, the correction counted — the ranking
    # byte-identical pre/post round-trip.
    assert reloaded.rank() == before_rank


def test_empty_run_load_is_a_value_never_a_refusal(tmp_path: Path) -> None:
    """A manifest-only file (register then exit) loads to the all-zero maps + the empty log; serve serves."""
    store_home = tmp_path / "runs"
    store = _register(store_home)
    reloaded = Persist.load(store_home, store.run_id)
    census = reloaded.census()
    assert census.vote_log == ()
    assert set(census.per_pair_counts.values()) == {0}
    assert set(census.per_item_counts.values()) == {0}
    assert reloaded.serve() == ("a", "b", 0)  # the first scheduled pair, count 0


def test_double_cast_absorbed_count_unchanged(tmp_path: Path) -> None:
    """A byte-identical re-cast (the crash-retry form) acks loudly and appends NOTHING — never double-counted."""
    store_home = tmp_path / "runs"
    store = _register(store_home)
    first_id, first_record, first_count, first_ack = store.cast(
        ("a", "b"),
        "prefer-a",
        comparator_id="x",
        comparator_class="human",
    )
    second_id, second_record, second_count, second_ack = store.cast(
        ("a", "b"),
        "prefer-a",
        comparator_id="x",
        comparator_class="human",
    )
    # The door's loud ack — the dedup IS the idempotence; the store appends NOTHING on the ack (R9 at
    # the file tier; the crash-retry re-casts THROUGH the store, never hand-writes the file — a
    # hand-written double line is the id-sequence corruption, refused at the pre-pass per §4 trigger 6).
    assert first_ack is False
    assert second_ack is True
    assert second_id == first_id
    assert second_record.vote_id == first_record.vote_id
    assert second_count == first_count
    run_file = store_home / f"{store.run_id}.jsonl"
    # ONE vote line in the file — the cleaner file wins.
    assert len(run_file.read_text().splitlines()) == 2
    reloaded = Persist.load(store_home, store.run_id)
    census = reloaded.census()
    assert len(census.vote_log) == 1
    assert census.per_pair_counts == store.census().per_pair_counts
    assert census.per_item_counts == store.census().per_item_counts


def test_swapped_presentation_round_trip(tmp_path: Path) -> None:
    """The swapped cast's line carries the wire's bytes; the load replays the mapping identically."""
    store_home = tmp_path / "runs"
    store = _register(store_home)
    store.cast(("b", "a"), "prefer-a", comparator_id="x", comparator_class="human", presentation_order="swapped")
    # THE LINE — the wire's faithful bytes: the presented pair, the winner as sent, the token.
    run_file = store_home / f"{store.run_id}.jsonl"
    lines = [json.loads(line) for line in run_file.read_text().splitlines()]
    assert lines[1]["pair"] == ["b", "a"]
    assert lines[1]["winner"] == "prefer-a"
    assert lines[1]["presentation_order"] == "swapped"
    # The fresh load — the re-cast replays the door's mapping: the record canonical + mapped.
    reloaded = Persist.load(store_home, store.run_id)
    log = reloaded.census().vote_log
    assert log[0].pair == Pair(item_a="a", item_b="b")
    assert log[0].winner == "prefer-b"
    assert log[0].presentation_order == "swapped"
    # The census's maps round-trip — the canonical pair keyed, the mapped winner counted.
    assert reloaded.census().per_pair_counts == store.census().per_pair_counts


def test_legacy_lines_load_clean_canonical_default(tmp_path: Path) -> None:
    """A pre-field line (the field stripped) loads clean — the absent field the honest canonical default."""
    store_home = tmp_path / "runs"
    store = _register(store_home)
    store.cast(("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    store.cast(("a", "b"), "prefer-a", comparator_id="y", comparator_class="llm")
    run_file = store_home / f"{store.run_id}.jsonl"
    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
    del entries[1]["presentation_order"]
    run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))
    reloaded = Persist.load(store_home, store.run_id)
    log = reloaded.census().vote_log
    assert log[0].presentation_order == "canonical"
    assert reloaded.serve() == ("a", "b", 2)  # the pre-field corpus loads whole


def test_swapped_line_without_the_field_refuses(tmp_path: Path) -> None:
    """A swapped-presentation line with the token deleted refuses at the re-cast — never silently re-labeled."""
    store_home = tmp_path / "runs"
    store = _register(store_home)
    store.cast(("b", "a"), "prefer-a", comparator_id="x", comparator_class="human", presentation_order="swapped")
    run_file = store_home / f"{store.run_id}.jsonl"
    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
    del entries[1]["presentation_order"]
    run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))
    with pytest.raises(VotesRefusedError) as info:
        Persist.load(store_home, store.run_id)
    assert "never silently re-ordered" in str(info.value)


def test_presentation_field_contradictions_refused(tmp_path: Path) -> None:
    """The token contradicting the pair's order refuses; an unknown token refuses at the pre-pass."""
    store_home = tmp_path / "runs"
    store = _register(store_home)
    store.cast(("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    run_file = store_home / f"{store.run_id}.jsonl"
    # The canonical-cited line relabeled swapped — the contradiction refused at the re-cast.
    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
    entries[1]["presentation_order"] = "swapped"
    run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))
    with pytest.raises(VotesRefusedError):
        Persist.load(store_home, store.run_id)
    # An unknown token — the pre-pass's form check, the legal set named.
    entries[1]["presentation_order"] = "sideways"
    run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))
    with pytest.raises(StoreRefusedError) as info:
        Persist.load(store_home, store.run_id)
    assert "presentation_order" in str(info.value)


def test_manifest_seventh_key_grammar(tmp_path: Path) -> None:
    """A malformed ask_policy on the manifest line refuses at load — the grammar ThreePart-shaped.

    The wrong kind, the s below 1, the mistyped member — each hand-written policy
    refusing with the grammar named (expected), the line named (found), the repair (next).
    """
    store_home = tmp_path / "runs"
    store = _register(store_home)
    run_file = store_home / f"{store.run_id}.jsonl"
    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
    # The malformed policies — hand-written onto the manifest line (the register never wrote them).
    malformed = [
        # The wrong kind — the legal kind named in the expected.
        ({"kind": "full-enumeration", "s": 10, "seed": 1}, "binary-insertion-spine"),
        # The s below 1 — the floor named in the expected.
        ({"kind": "binary-insertion-spine", "s": 0, "seed": 1}, "int >= 1"),
        # The mistyped member — the seed a string, the integer grammar named.
        ({"kind": "binary-insertion-spine", "s": 10, "seed": "1"}, "JSON integer"),
    ]
    for policy, grammar in malformed:
        entries[0]["ask_policy"] = policy
        run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))
        with pytest.raises(StoreRefusedError) as info:
            Persist.load(store_home, store.run_id)
        message = str(info.value)
        # The three-part refusal — expected, found, next — the manifest line named in the found.
        assert "expected:" in message
        assert "found:" in message
        assert "next:" in message
        assert "line 1" in message
        assert grammar in message


def test_backcompat_six_key_legacy(tmp_path: Path) -> None:
    """A legacy six-key manifest (no ask_policy) loads the run whole — the additive law's proof.

    The register knob absent means the line carries no key; the load replays
    the legacy full schedule byte-identically.
    """
    store_home = tmp_path / "runs"
    store = _register(store_home)
    store.cast(("a", "b"), "prefer-a", comparator_id="x", comparator_class="human")
    store.cast(("a", "b"), "prefer-a", comparator_id="y", comparator_class="llm")
    run_file = store_home / f"{store.run_id}.jsonl"
    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
    # The register knob ABSENT — the manifest line carries no key: the six-key legacy form, the honest default.
    assert "ask_policy" not in entries[0]
    before = store.census()
    reloaded = Persist.load(store_home, store.run_id)
    after = reloaded.census()
    # The round trip byte-identical — the maps and every clock-free cast field, the absent key never a divergence.
    assert after.per_pair_counts == before.per_pair_counts
    assert after.per_item_counts == before.per_item_counts
    for pre, post in zip(before.vote_log, after.vote_log, strict=True):
        assert _clock_free(post) == _clock_free(pre)
    # The legacy behavior — the full C(3,2) enumeration's first pair served to the anonymous judge.
    assert reloaded.serve() == ("a", "b", 2)


def test_three_element_manifest_loads_descriptions_carried(tmp_path: Path) -> None:
    """A three-element manifest line (2- and 3-length rows mixed) loads — the descriptions carried."""
    store_home = tmp_path / "runs"
    store = _register(store_home)
    # THE BOTH-FORMS LINE — hand-written (the loader's own arc, the file's idiom): a 2-length
    # row beside 3-length rows, the pre-cycle form beside the lane's, one line carrying both laws.
    run_file = store_home / f"{store.run_id}.jsonl"
    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
    entries[0]["items"] = [
        ["a", "one"],
        ["b", "two", "the second item's description"],
        ["c", "three", "the third item's description"],
    ]
    run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))
    reloaded = Persist.load(store_home, store.run_id)
    # THE DOOR'S MANIFEST CARRYING THE DESCRIPTIONS — the 2-length row's "" the honest default.
    assert [(row.id, row.label, row.description) for row in reloaded.manifest().items] == [
        ("a", "one", ""),
        ("b", "two", "the second item's description"),
        ("c", "three", "the third item's description"),
    ]
    # The load is a load — the universe intact, the first scheduled pair served.
    assert reloaded.serve() == ("a", "b", 0)


def test_manifest_items_third_element_only_when_present(tmp_path: Path) -> None:
    """The write's conditional form — the third element only when non-empty, the bare rows two-element."""
    described_home = tmp_path / "runs-described"
    described = Persist.register(
        described_home,
        (("a", "one"), ("b", "two", "the second item's description"), ("c", "three", "")),
        operator=_declaration(),
    )
    described_file = described_home / f"{described.run_id}.jsonl"
    described_entries = [json.loads(line) for line in described_file.read_text().splitlines()]
    # THE CONDITIONAL THIRD — the non-empty description rides as the third element; the empty
    # one omits it (present-but-empty is not non-empty); the bare pair two-element bytes.
    assert described_entries[0]["items"] == [
        ["a", "one"],
        ["b", "two", "the second item's description"],
        ["c", "three"],
    ]
    # THE DESCRIPTIONLESS RUN — the pre-cycle line's form whole, every row two-element.
    bare_home = tmp_path / "runs-bare"
    bare = Persist.register(bare_home, ITEMS, operator=_declaration())
    bare_file = bare_home / f"{bare.run_id}.jsonl"
    bare_entries = [json.loads(line) for line in bare_file.read_text().splitlines()]
    assert bare_entries[0]["items"] == [["a", "one"], ["b", "two"], ["c", "three"]]


def test_judge_classes_round_trip(tmp_path: Path) -> None:
    """The declared set rides the line and loads back — the sorted array written, the tuple reconstructed."""
    store_home = tmp_path / "runs"
    store = Persist.register(store_home, ITEMS, operator=_declaration(), judge_classes=["human"])
    # THE LINE — the key written ONLY when declared: the sorted array on the manifest line.
    run_file = store_home / f"{store.run_id}.jsonl"
    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
    assert entries[0]["judge_classes"] == ["human"]
    # The round trip — the load's reconstruction lands the frozen tuple at the door.
    reloaded = Persist.load(store_home, store.run_id)
    assert reloaded.manifest().judge_classes == ("human",)
    assert reloaded.serve() == ("a", "b", 0)


def test_legacy_manifest_defaults_judge_classes(tmp_path: Path) -> None:
    """A hand-written line WITHOUT the key loads with the default — the loader's both-forms law."""
    store_home = tmp_path / "runs"
    store = Persist.register(store_home, ITEMS, operator=_declaration(), judge_classes=["human"])
    run_file = store_home / f"{store.run_id}.jsonl"
    entries = [json.loads(line) for line in run_file.read_text().splitlines()]
    # The hand-written pre-key form — the key stripped: the legacy corpus's own line.
    assert "judge_classes" in entries[0]
    del entries[0]["judge_classes"]
    run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))
    reloaded = Persist.load(store_home, store.run_id)
    # The ABSENT key — the registry's default at the reconstruction, never a refusal.
    assert reloaded.manifest().judge_classes == ("human", "llm")
    assert reloaded.serve() == ("a", "b", 0)


def test_judge_classes_malformed_refused(tmp_path: Path) -> None:
    """A malformed judge_classes on the manifest line refuses at load — the grammar named, the line named."""
    store_home = tmp_path / "runs"
    store = Persist.register(store_home, ITEMS, operator=_declaration())
    run_file = store_home / f"{store.run_id}.jsonl"
    # The malformed declared sets — hand-written onto the manifest line (the register never wrote them).
    malformed: list[tuple[str | list[str], str]] = [
        ("human", "line 1: 'human'"),  # not a list
        (["human", "robot"], "line 1: ['human', 'robot']"),  # a class outside the vocabulary
        (["human", "human"], "line 1: ['human', 'human']"),  # a repeated member
        ([], "line 1: []"),  # the empty set
    ]
    for value, found in malformed:
        entries = [json.loads(line) for line in run_file.read_text().splitlines()]
        entries[0]["judge_classes"] = value
        run_file.write_text("".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries))
        with pytest.raises(StoreRefusedError) as info:
            Persist.load(store_home, store.run_id)
        assert info.value.expected == (
            "the 'judge_classes' field a non-empty JSON array of distinct classes from ['human', 'llm']"
        )
        assert info.value.found == found
        assert "next:" in str(info.value)
