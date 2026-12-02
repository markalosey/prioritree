<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesize/tie-arcs-b

**Route:** prioritree-decision-optimization (executing) | **Events:** 11 | **Reports:** 10

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T00:41:39Z |
| 2 | report | togo | 2026-12-02T04:13:55Z |
| 3 | report | togo | 2026-12-02T04:18:33Z |
| 4 | report | togo | 2026-12-02T04:24:09Z |
| 5 | report | togo | 2026-12-02T04:34:48Z |
| 6 | report | togo | 2026-12-02T04:42:32Z |
| 7 | report | togo | 2026-12-02T04:53:00Z |
| 8 | report | togo | 2026-12-02T05:03:27Z |
| 9 | report | togo | 2026-12-02T05:38:07Z |
| 10 | report | togo | 2026-12-02T05:51:10Z |
| 11 | report | togo | 2026-12-02T05:57:10Z |
## Reported by togo — 2026-12-02T04:13:55Z

ARC 1 of 3 — test_validator_catches_pathed_tie_carried (tie-cure.md §6 arc 5: the bidirectional arm's catch — a crafted case where converted edges path a converted tie pair at the chain direction ⇒ the mis-classed arm's refusal, the pair named; the arc asserts the validator, so the NEW ThreePart expected byte is asserted byte-exact). The crafted shape, verified against the landed seam (tally.py :350-415, derivation.py :126-158): the spine's (a, b) counted 2-2 places b left of a (the tie ⇒ no-edge law), so b reaches nothing at the license-time graph — its two unprobed pairs convert, never license: (b, c) rides a strict verdict ("counted", its record re-entering counting at the tally's own graph — the edge real there), (b, d) rides a counted 2-2 ("tie-carried", the fourth class). The tally's dominance graph carries b→c→d (the converted pair's strict record the edge the license-time graph never saw), so (b, d) PATHS at the chain direction b=0 → d=3 while the emission would mark it "indistinguishable" — the mis-classing caught, the dressed-license arm empty (no closure-licensed pair exists in the shape, the mis-classed section the lone found). The test first asserts the crafted shape at the derivation's own license map (the converted classes, no closure-licensed), then the refusal's three fields. One hunk, appended at the file's true end (line 674), context byte-exact against the read. The diff (59 lines total: 2 file headers + 1 hunk header + 3 context + 53 added):

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -672,3 +672,53 @@
         _BD_PAIR: 2,
         _CD_PAIR: 2,
     }
+
+
+def test_validator_catches_pathed_tie_carried() -> None:
+    """A tie-carried pair the counted graph paths — the mis-classed arm's refusal, the pair named."""
+    ids = ("a", "b", "c", "d")
+    manifest = dataclasses.replace(
+        _manifest(ids),
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
+    )
+    # The crafted shape: the spine's (a, b) tie places b left of a (the tie ⇒
+    # no-edge law), so b reaches nothing at the license-time graph — its two
+    # unprobed pairs convert, never license: (b, c) rides a strict verdict
+    # ("counted" — its record RE-ENTERING counting, the edge real at the
+    # tally's own graph), (b, d) rides a counted 2-2 ("tie-carried", the
+    # fourth class).
+    votes = (
+        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
+        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
+        _vote("VOTE-0004", _AD_PAIR, PREFER_A),
+        _vote("VOTE-0005", _CD_PAIR, PREFER_A),
+        _vote("VOTE-0006", _BC_PAIR, PREFER_A),
+        _vote("VOTE-0007", _BD_PAIR, PREFER_A),
+        _vote("VOTE-0008", _BD_PAIR, PREFER_B, comparator_class="llm"),
+    )
+    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
+    vote_dicts = [
+        {
+            "vote_id": record.vote_id,
+            "run_id": record.run_id,
+            "pair": (record.pair.item_a, record.pair.item_b),
+            "winner": record.winner,
+            "comparator_id": record.comparator_id,
+            "comparator_class": record.comparator_class,
+            "supersedes": record.supersedes,
+        }
+        for record in votes
+    ]
+    derived = derive(frozenset(ids), 7, policy, vote_dicts)
+    assert derived.license_classes[("b", "c")] == "counted"
+    assert derived.license_classes[("b", "d")] == "tie-carried"
+    assert "closure-licensed" not in set(derived.license_classes.values())
+    # The bidirectional arm's catch: the converted (b, c) edge paths b to d
+    # at the chain direction — the emission may not mark (b, d)
+    # "indistinguishable" while the counted graph carries its precedence.
+    with pytest.raises(TallyRefusedError) as exc_info:
+        tally_votes(manifest, votes)
+    assert exc_info.value.expected == (
+        "every closure-licensed pair pathed in the counted graph and no tie-carried pair pathed "
+        "(the license's assertion direction — the chain-earlier reaches the chain-later)"
+    )
+    assert exc_info.value.found == "mis-classed tie-carried pairs (pathed): (b, d)"
+    assert exc_info.value.next_action == "a validator failure is a derivation bug — never cured by voting"
```

The zero-ignore bar held (no ignores owed); the tree's idiom held (fixtures in-file, `_vote`/`_manifest`/pair constants reused, single-line docstring, the direct-derive precedent of test_served_subset_declared). — togo (統合), ARC 1 of 3 filed; arcs 2-3 (test_validator_demand_assertion_direction, test_emission_marks_tie_carried_pairs) the packet's remaining flights.
## Reported by togo — 2026-12-02T04:18:33Z

ARC 1 CORRECTED — the hunk header's post-image count fixed (-3,+53 → -3,+56), the content unchanged.

ARC 1 of 3 — test_validator_catches_pathed_tie_carried (tie-cure.md §6 arc 5: the bidirectional arm's catch — a crafted case where converted edges path a converted tie pair at the chain direction ⇒ the mis-classed arm's refusal, the pair named; the arc asserts the validator, so the NEW ThreePart expected byte is asserted byte-exact). The crafted shape, verified against the landed seam (tally.py :350-415, derivation.py :126-158): the spine's (a, b) counted 2-2 places b left of a (the tie ⇒ no-edge law), so b reaches nothing at the license-time graph — its two unprobed pairs convert, never license: (b, c) rides a strict verdict ("counted", its record re-entering counting at the tally's own graph — the edge real there), (b, d) rides a counted 2-2 ("tie-carried", the fourth class). The tally's dominance graph carries b→c→d (the converted pair's strict record the edge the license-time graph never saw), so (b, d) PATHS at the chain direction b=0 → d=3 while the emission would mark it "indistinguishable" — the mis-classing caught, the dressed-license arm empty (no closure-licensed pair exists in the shape, the mis-classed section the lone found). The test first asserts the crafted shape at the derivation's own license map (the converted classes, no closure-licensed), then the refusal's three fields. One hunk, appended at the file's true end (line 674), context byte-exact against the read. The diff (59 lines total: 2 file headers + 1 hunk header + 3 context + 53 added):

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -672,3 +672,56 @@
 _BD_PAIR: 2,
 _CD_PAIR: 2,
 }
+
+
+def test_validator_catches_pathed_tie_carried() -> None:
+    """A tie-carried pair the counted graph paths — the mis-classed arm's refusal, the pair named."""
+    ids = ("a", "b", "c", "d")
+    manifest = dataclasses.replace(
+        _manifest(ids),
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
+    )
+    # The crafted shape: the spine's (a, b) tie places b left of a (the tie ⇒
+    # no-edge law), so b reaches nothing at the license-time graph — its two
+    # unprobed pairs convert, never license: (b, c) rides a strict verdict
+    # ("counted" — its record RE-ENTERING counting, the edge real at the
+    # tally's own graph), (b, d) rides a counted 2-2 ("tie-carried", the
+    # fourth class).
+    votes = (
+        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
+        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
+        _vote("VOTE-0004", _AD_PAIR, PREFER_A),
+        _vote("VOTE-0005", _CD_PAIR, PREFER_A),
+        _vote("VOTE-0006", _BC_PAIR, PREFER_A),
+        _vote("VOTE-0007", _BD_PAIR, PREFER_A),
+        _vote("VOTE-0008", _BD_PAIR, PREFER_B, comparator_class="llm"),
+    )
+    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
+    vote_dicts = [
+        {
+            "vote_id": record.vote_id,
+            "run_id": record.run_id,
+            "pair": (record.pair.item_a, record.pair.item_b),
+            "winner": record.winner,
+            "comparator_id": record.comparator_id,
+            "comparator_class": record.comparator_class,
+            "supersedes": record.supersedes,
+        }
+        for record in votes
+    ]
+    derived = derive(frozenset(ids), 7, policy, vote_dicts)
+    assert derived.license_classes[("b", "c")] == "counted"
+    assert derived.license_classes[("b", "d")] == "tie-carried"
+    assert "closure-licensed" not in set(derived.license_classes.values())
+    # The bidirectional arm's catch: the converted (b, c) edge paths b to d
+    # at the chain direction — the emission may not mark (b, d)
+    # "indistinguishable" while the counted graph carries its precedence.
+    with pytest.raises(TallyRefusedError) as exc_info:
+        tally_votes(manifest, votes)
+    assert exc_info.value.expected == (
+        "every closure-licensed pair pathed in the counted graph and no tie-carried pair pathed "
+        "(the license's assertion direction — the chain-earlier reaches the chain-later)"
+    )
+    assert exc_info.value.found == "mis-classed tie-carried pairs (pathed): (b, d)"
+    assert exc_info.value.next_action == "a validator failure is a derivation bug — never cured by voting"
```

The zero-ignore bar held (no ignores owed); the tree's idiom held (fixtures in-file, `_vote`/`_manifest`/pair constants reused, single-line docstring, the direct-derive precedent of test_served_subset_declared). — togo (統合), ARC 1 of 3 filed; arcs 2-3 (test_validator_demand_assertion_direction, test_emission_marks_tie_carried_pairs) the packet's remaining flights.
## Reported by togo — 2026-12-02T04:24:09Z

ARC 1 CORRECTED-2 — the context lines' true indentation restored (the 8-space keys, the 4-space brace), the content unchanged.

ARC 1 of 3 — test_validator_catches_pathed_tie_carried (tie-cure.md §6 arc 5: the bidirectional arm's catch — a crafted case where converted edges path a converted tie pair at the chain direction ⇒ the mis-classed arm's refusal, the pair named; the arc asserts the validator, so the NEW ThreePart expected byte is asserted byte-exact). The crafted shape, verified against the landed seam (tally.py :350-415, derivation.py :126-158): the spine's (a, b) counted 2-2 places b left of a (the tie ⇒ no-edge law), so b reaches nothing at the license-time graph — its two unprobed pairs convert, never license: (b, c) rides a strict verdict ("counted", its record re-entering counting at the tally's own graph — the edge real there), (b, d) rides a counted 2-2 ("tie-carried", the fourth class). The tally's dominance graph carries b→c→d (the converted pair's strict record the edge the license-time graph never saw), so (b, d) PATHS at the chain direction b=0 → d=3 while the emission would mark it "indistinguishable" — the mis-classing caught, the dressed-license arm empty (no closure-licensed pair exists in the shape, the mis-classed section the lone found). The test first asserts the crafted shape at the derivation's own license map (the converted classes, no closure-licensed), then the refusal's three fields. One hunk, appended at the file's true end (line 674), context byte-exact against the read. The diff (59 lines total: 2 file headers + 1 hunk header + 3 context + 53 added):

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -672,3 +672,56 @@
         _BD_PAIR: 2,
         _CD_PAIR: 2,
     }
+
+
+def test_validator_catches_pathed_tie_carried() -> None:
+    """A tie-carried pair the counted graph paths — the mis-classed arm's refusal, the pair named."""
+    ids = ("a", "b", "c", "d")
+    manifest = dataclasses.replace(
+        _manifest(ids),
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
+    )
+    # The crafted shape: the spine's (a, b) tie places b left of a (the tie ⇒
+    # no-edge law), so b reaches nothing at the license-time graph — its two
+    # unprobed pairs convert, never license: (b, c) rides a strict verdict
+    # ("counted" — its record RE-ENTERING counting, the edge real at the
+    # tally's own graph), (b, d) rides a counted 2-2 ("tie-carried", the
+    # fourth class).
+    votes = (
+        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
+        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
+        _vote("VOTE-0004", _AD_PAIR, PREFER_A),
+        _vote("VOTE-0005", _CD_PAIR, PREFER_A),
+        _vote("VOTE-0006", _BC_PAIR, PREFER_A),
+        _vote("VOTE-0007", _BD_PAIR, PREFER_A),
+        _vote("VOTE-0008", _BD_PAIR, PREFER_B, comparator_class="llm"),
+    )
+    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
+    vote_dicts = [
+        {
+            "vote_id": record.vote_id,
+            "run_id": record.run_id,
+            "pair": (record.pair.item_a, record.pair.item_b),
+            "winner": record.winner,
+            "comparator_id": record.comparator_id,
+            "comparator_class": record.comparator_class,
+            "supersedes": record.supersedes,
+        }
+        for record in votes
+    ]
+    derived = derive(frozenset(ids), 7, policy, vote_dicts)
+    assert derived.license_classes[("b", "c")] == "counted"
+    assert derived.license_classes[("b", "d")] == "tie-carried"
+    assert "closure-licensed" not in set(derived.license_classes.values())
+    # The bidirectional arm's catch: the converted (b, c) edge paths b to d
+    # at the chain direction — the emission may not mark (b, d)
+    # "indistinguishable" while the counted graph carries its precedence.
+    with pytest.raises(TallyRefusedError) as exc_info:
+        tally_votes(manifest, votes)
+    assert exc_info.value.expected == (
+        "every closure-licensed pair pathed in the counted graph and no tie-carried pair pathed "
+        "(the license's assertion direction — the chain-earlier reaches the chain-later)"
+    )
+    assert exc_info.value.found == "mis-classed tie-carried pairs (pathed): (b, d)"
+    assert exc_info.value.next_action == "a validator failure is a derivation bug — never cured by voting"
```

The zero-ignore bar held (no ignores owed); the tree's idiom held (fixtures in-file, `_vote`/`_manifest`/pair constants reused, single-line docstring, the direct-derive precedent of test_served_subset_declared). — togo (統合), ARC 1 of 3 filed; arcs 2-3 (test_validator_demand_assertion_direction, test_emission_marks_tie_carried_pairs) the packet's remaining flights.
## Reported by togo — 2026-12-02T04:34:48Z

ARC 2 of 3 — test_validator_demand_assertion_direction (togo; packet synthesize/tie-arcs-b; route prioritree-decision-optimization; the tie-cure build's tally arcs, tie-cure.md §6's tally half's second; 2026-12-01). AUTHORING ONLY held: no writes, no edits, no runs — the two reads (the brief's §6 tally half; test_tally.py's tail at 727, ARC 1's closing asserts) and this report the flight's whole cargo.

THE ARC (the brief's (w12, w13)-shaped case): the assertion-direction path exists — the chain-earlier e reaching a over the probes' counted edges; the record unanimous — every canonical pair 2-0 (1 human + 1 llm, the lex-later item winning), the licensed pair's own record e beats a at both classes; the id-order inverted — the chain settles (e, d, c, b, a), the never-probed (a, e) canonical-earlier yet CHAIN-LATER ⇒ THE GATE PASSES, the emission whole at the hand-computed ranked groups (("e",), ("d",), ("c",), ("b",), ("a",)) — while the OLD canonical demand (pair[0] reaches pair[1]) would have refused the same bytes: a's zero counted wins leave reach(a) = {a}.

THE CRAFT'S GROUNDING (no claim without evidence): the spine's verdicts every "b" — the chain (e, d, c, b, a) the derivation twin's own asserted chain at the same verdict shape (test_license_assertion_direction_chain_order, tests/test_derivation.py:320); the license classes — (a, d) and (a, e) both licensed over the probes' strict scoped edges, the seed-7 s=1 draw taking (a, d) (verify-sampled — its agreeing unanimous verdict no withdrawal, its votes meeting quorum + corroboration) and (a, e) surviving closure-licensed, the validator's arm-(i) subject — the two-list seed-7 draw's no-swap pinned at the tree's own green bytes (test_gate_rescoped_universe's (a, c) draw, tests/test_tally.py:633); the validator's demand at the assertion direction — direction (e, a), a ∈ reach(e) over the counted graph (b→a, c→a, c→b, d→a, d→b, d→c, e→b, e→c, e→d) — PASSES; the coverage gate's legs met at all nine counted pairs (2-of-1 quorum, human+llm each, connected, no zero-coverage item); the waiver at the datum — the licensed pair absent from the coverage's own counts while its unanimous record rides the log.

THE HUNK: ONE, appended at the file's true end (line 727, ARC 1's closing asserts the context — byte-exact, TRUE indentation), the header counts exact: @@ -725,3 +725,71 @@ — the post-image 71 = 3 context + 68 added (2 blank separators + the 66-line test). The zero-ignore bar held: no ignores owed (the file's PLR0913 ruling stands untouched); every line under the 120 bar; the tree's fixture idiom (frozen manifest + frozen records, the inline Pair for the five-id pairs per the dressed-license arc's own precedent).

THE DIFF:

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -725,3 +725,71 @@
     )
     assert exc_info.value.found == "mis-classed tie-carried pairs (pathed): (b, d)"
     assert exc_info.value.next_action == "a validator failure is a derivation bug — never cured by voting"
+
+
+def test_validator_demand_assertion_direction() -> None:
+    """The demand at the chain's order — the id-inverted license passes where the old canonical bytes refused."""
+    ids = ("a", "b", "c", "d", "e")
+    manifest = dataclasses.replace(
+        _manifest(ids),
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
+    )
+    # The (w12, w13)-shaped case: every record unanimous for the canonical
+    # pair's lex-later item — the chain settles fully inverted (e, d, c, b, a),
+    # the never-probed (a, e) licensed at the CHAIN direction (the chain-earlier
+    # e reaching a over the probes' counted edges) while its canonical
+    # id-sorted form reads (a, e) — a's reach a alone; the seed-7 s=1 draw takes
+    # (a, d), (a, e) surviving closure-licensed, its own unanimous record
+    # (e beats a, both classes) carried in the log, waived at the count.
+    votes = (
+        _vote("VOTE-0001", _AB_PAIR, PREFER_B),
+        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0003", _AC_PAIR, PREFER_B),
+        _vote("VOTE-0004", _AC_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0005", _AD_PAIR, PREFER_B),
+        _vote("VOTE-0006", _AD_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0007", Pair(item_a="a", item_b="e"), PREFER_B),
+        _vote("VOTE-0008", Pair(item_a="a", item_b="e"), PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0009", _BC_PAIR, PREFER_B),
+        _vote("VOTE-0010", _BC_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0011", _BD_PAIR, PREFER_B),
+        _vote("VOTE-0012", _BD_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0013", Pair(item_a="b", item_b="e"), PREFER_B),
+        _vote("VOTE-0014", Pair(item_a="b", item_b="e"), PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0015", _CD_PAIR, PREFER_B),
+        _vote("VOTE-0016", _CD_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0017", Pair(item_a="c", item_b="e"), PREFER_B),
+        _vote("VOTE-0018", Pair(item_a="c", item_b="e"), PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0019", Pair(item_a="d", item_b="e"), PREFER_B),
+        _vote("VOTE-0020", Pair(item_a="d", item_b="e"), PREFER_B, comparator_class="llm"),
+    )
+    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
+    vote_dicts = [
+        {
+            "vote_id": record.vote_id,
+            "run_id": record.run_id,
+            "pair": (record.pair.item_a, record.pair.item_b),
+            "winner": record.winner,
+            "comparator_id": record.comparator_id,
+            "comparator_class": record.comparator_class,
+            "supersedes": record.supersedes,
+        }
+        for record in votes
+    ]
+    derived = derive(frozenset(ids), 7, policy, vote_dicts)
+    assert derived.chain == ("e", "d", "c", "b", "a")
+    assert derived.license_classes[("a", "e")] == "closure-licensed"
+    assert derived.license_classes[("a", "d")] == "verify-sampled"
+    assert derived.re_asks == ()
+    # THE GATE PASSES at the assertion's direction — the chain-earlier e's
+    # counted path to a real; the OLD canonical demand (a reaches e) would
+    # have refused on these same bytes: a's zero counted wins leave its
+    # reach a alone, the licensed pair's unanimous record waived, never
+    # counted.
+    result = tally_votes(manifest, votes)
+    assert result.coverage.done is True
+    assert result.ranked_groups == (("e",), ("d",), ("c",), ("b",), ("a",))
+    assert result.per_item_wins["a"] == 0
+    # The unanimous record carried in the log, never counted (the waiver) —
+    # the licensed pair absent from the coverage's own maps.
+    assert Pair(item_a="a", item_b="e") not in result.coverage.pair_counts
```

— togo (統合), the integration seat; the arc's diff the applier's, the ruling never this seat's act.
## Reported by togo — 2026-12-02T04:42:32Z

ARC 3 of 3 — test_emission_marks_tie_carried_pairs (packet synthesize/tie-arcs-b; togo; 2026-12-01). The third of the brief's five tally arcs (tie-cure.md §6's arc 7) AUTHORED: the apply-ready unified diff for tests/test_tally.py, ONE hunk appended at the file's true end — ARC 2's last three lines (793-795) the context byte-exact, the hunk header's counts exact (pre-image 793,3; post-image 793,73 = 3 context + 70 added), the added 70 = the two-blank separator + the whole test.

THE ARC'S RULED SHAPE HELD: (1) the tie_carried field carries the marked pairs; (2) the ranked_groups native; (3) the legacy emission's field EMPTY. THE CRAFTED MINI (n=4, the fixtures-alone bar): the (a, b) probe's counted 1-1 tie places b left of a (the tie ⇒ no-edge law), b's every pair a 1-1 split — no strict verdict leaves b, its two unprobed pairs convert "tie-carried" (the record's own "indistinguishable"), both unpathed at the chain direction (the validator's arms green, no closure-licensed at the shape, the emission PASSES): the spine chain (b, a, c, d), the probes (a,b)/(a,c)/(a,d)/(c,d) corroborated human+llm, the converted (b,c)/(b,d) each 1 human prefer-a + 1 llm prefer-b.

THE ASSERTIONS EXERCISING THE LANDED SEAM TRULY: derive re-derived at the test's own hand (the same pure call tally_votes makes — chain pinned, (b,c)/(b,d) "tie-carried", no closure-licensed); tally.py's datum seam (:650 the legacy (), :682-684 the sorted marking over derived.license_classes, :764 the emission) — result.tie_carried == (("b", "c"), ("b", "d")), canonical id-sorted within, the list id-sorted; the native form UNCHANGED — ranked_groups (("a",), ("b", "c"), ("d",)), the marked (b, c) sitting INSIDE one equal-score run (the symmetric 3/3 contributions — the marking rides the datum, never an imposed group), (b, d) marked yet split across groups; the hand-computed per-item maps (a 5/1, b 3/3, c 3/3, d 1/5); the legacy half — the SAME twelve records at the plain manifest (full-v1) mark NOTHING (legacy.tie_carried == ()), every native field byte-identical (groups/wins/losses equal) — the additive law at the emission, the lone difference the empty datum.

AUTHORING ONLY — no file writes, no runs, no code edits; the one write this report op. The zero-ignore bar held (no ignores in the added bytes); the tree's idiom held (the _manifest/_vote fixtures, ARC 1-2's vote_dicts block, one-line test docstring, the two-blank separator, every line within the 120 fence).

THE DIFF (apply-ready, one hunk, the context byte-exact, TRUE INDENTATION):

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -793,3 +793,73 @@
     # The unanimous record carried in the log, never counted (the waiver) —
     # the licensed pair absent from the coverage's own maps.
     assert Pair(item_a="a", item_b="e") not in result.coverage.pair_counts
+
+
+def test_emission_marks_tie_carried_pairs() -> None:
+    """The tie-carried marking rides the additive datum — the groups native, the legacy emission's field empty."""
+    ids = ("a", "b", "c", "d")
+    manifest = dataclasses.replace(
+        _manifest(ids),
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
+    )
+    # The crafted shape: the (a, b) probe's counted 1-1 tie places b left of
+    # a (the tie ⇒ no-edge law) and b's every pair rides a 1-1 split — no
+    # strict verdict leaves b, its two unprobed pairs convert "tie-carried"
+    # (the record's own "indistinguishable"), both unpathed at the chain
+    # direction, the validator's arms green.
+    votes = (
+        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
+        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
+        _vote("VOTE-0004", _AC_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0005", _AD_PAIR, PREFER_A),
+        _vote("VOTE-0006", _AD_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0007", _CD_PAIR, PREFER_A),
+        _vote("VOTE-0008", _CD_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0009", _BC_PAIR, PREFER_A),
+        _vote("VOTE-0010", _BC_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0011", _BD_PAIR, PREFER_A),
+        _vote("VOTE-0012", _BD_PAIR, PREFER_B, comparator_class="llm"),
+    )
+    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
+    vote_dicts = [
+        {
+            "vote_id": record.vote_id,
+            "run_id": record.run_id,
+            "pair": (record.pair.item_a, record.pair.item_b),
+            "winner": record.winner,
+            "comparator_id": record.comparator_id,
+            "comparator_class": record.comparator_class,
+            "supersedes": record.supersedes,
+        }
+        for record in votes
+    ]
+    derived = derive(frozenset(ids), 7, policy, vote_dicts)
+    assert derived.chain == ("b", "a", "c", "d")
+    assert derived.license_classes[("b", "c")] == "tie-carried"
+    assert derived.license_classes[("b", "d")] == "tie-carried"
+    assert "closure-licensed" not in set(derived.license_classes.values())
+    result = tally_votes(manifest, votes)
+    assert result.coverage_form == "spine-sampled-v1"
+    # The marking's datum: the marked pairs canonical id-sorted within, the
+    # list id-sorted — each pair counted at the record, its scoped verdict
+    # the 1-1 "indistinguishable" (tied ON EVIDENCE — distinct from a bare
+    # score-tie never asked).
+    assert result.tie_carried == (("b", "c"), ("b", "d"))
+    # The native form UNCHANGED — the marking rides the datum, never an
+    # imposed group: (b, c) marked yet sitting INSIDE one equal-score run
+    # (the symmetric 3/3 contributions equal scores), (b, d) marked and
+    # split across groups.
+    assert result.ranked_groups == (("a",), ("b", "c"), ("d",))
+    assert result.per_item_wins == {"a": 5, "b": 3, "c": 3, "d": 1}
+    assert result.per_item_losses == {"a": 1, "b": 3, "c": 3, "d": 5}
+    assert result.coverage.done is True
+    legacy = tally_votes(_manifest(ids), votes)
+    # The legacy emission's field EMPTY — the same twelve records at the
+    # full-v1 form mark NOTHING, every native field byte-identical: the
+    # marking additive, the lone difference the empty datum.
+    assert legacy.coverage_form == "full-v1"
+    assert legacy.tie_carried == ()
+    assert legacy.ranked_groups == result.ranked_groups
+    assert legacy.per_item_wins == result.per_item_wins
+    assert legacy.per_item_losses == result.per_item_losses
```

— togo (統合), the integration seat; the diff's apply and the suite's green jikko's at the build, this report the seat's one write; arcs 4-5 (test_converted_records_recounted, test_reduced_tally_emits_at_tie_structure) remain for the next flights.
## Reported by togo — 2026-12-02T04:53:00Z

ARC 4 of 5 — test_converted_records_recounted (togo; packet synthesize/tie-arcs-b; route prioritree-decision-optimization; 2026-12-01): the tally arcs' fourth, the apply-ready unified diff authored — AUTHORING ONLY (no file writes, no code edits, no runs; this packet report the one write owed). THE READ-FIRST HELD: (1) the brief reports/synthesize/tie-cure.md §6's tally half — the fourth of the five tally arcs in the brief's order: "test_converted_records_recounted — the converted pairs' records in the coverage's pair_counts/pair_class_counts (the record-override cured at the datum)", read with §5's law (the waiver covers the closure-licensed ALONE; the converted pairs' records RE-ENTER counting — the strict verdicts real edges at the score layer, the 2-2s the symmetric contributions, zero precedence) and §2/§3's landed seams (the validator's bidirectional arms, the tie_carried marking — ARC 3's test the file's tail); (2) tests/test_tally.py's TAIL — the file ends at line 865 at test_emission_marks_tie_carried_pairs's closing legacy asserts, the context bytes read byte-exact.

THE FIXTURE, hand-simulated at the seam's true bytes (tally.py's waiver guard :235-245, the policy-keyed expected-set construction, the bidirectional validator; derivation.py's spine, the license-time graph, the conversion classer): the (a, b) probe rides a counted 1-1 (human prefer-a, llm prefer-b) — the tie ⇒ no-edge law leaves b edge-less at the license-time graph — and c's strict loss to d (prefer-b, both classes) places d left of c, the chain settling (b, a, d, c) at four probes ((a, b), (a, c), (a, d), (c, d)). b's two unprobed pairs NEVER path, never license, and enter the ask-set — (b, c) at a strict scoped verdict (the conversion's "counted" class, its record already carried), (b, d) at a counted 1-1 ("tie-carried", the fourth class) — both riding re_asks, their four records carried in the log. NOTHING closure-licensed (sampled empty, no draw), so the waiver's guard never fires: the recount IS the story. THE ASSERTIONS: the derived grounding byte-exact (chain, ask_order, re_asks, the two converted classes, sampled empty, no closure-licensed); the coverage's datum maps the WHOLE six-pair universe — the converted pairs' four records counted at full weighted 2, both classes carried in pair_class_counts (the record-override cured at the datum); the score layer carrying the strict verdict's real edges (b's two (b, c) wins, c's six losses, the ranking (("a",), ("b",), ("d",), ("c",))); the 1-1's symmetric contributions one win and one loss each to b and d, never a TIE verdict (per_item_ties all zero); the marking honest (tie_carried (("b", "d"),) — the marked pair counted at the record, inside the datum maps).

THE DIFF — 96 lines (2 file headers, 1 hunk header, 3 context, 90 added), ONE hunk at the file's true end, the context bytes byte-exact (lines 863-865), the hunk's counts EXACT (post-image 93 = context 3 + added 90):

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -863,3 +863,93 @@ def test_emission_marks_tie_carried_pairs() -> None:
     assert legacy.ranked_groups == result.ranked_groups
     assert legacy.per_item_wins == result.per_item_wins
     assert legacy.per_item_losses == result.per_item_losses
+
+
+def test_converted_records_recounted() -> None:
+    """The converted pairs' records re-enter counting — the coverage's datum maps carry them at full weight."""
+    ids = ("a", "b", "c", "d")
+    manifest = dataclasses.replace(
+        _manifest(ids),
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
+    )
+    # The crafted shape: the (a, b) probe rides a counted 1-1 — the tie ⇒
+    # no-edge law leaves b edge-less at the license-time graph — and d's
+    # strict win over c places d left of it, the chain settling
+    # (b, a, d, c): b's two unprobed pairs NEVER path, never license, and
+    # enter the ask-set instead — (b, c) at a strict scoped verdict (the
+    # conversion's "counted", its record already carried), (b, d) at a
+    # counted 1-1 ("tie-carried", the fourth class), both riding re_asks
+    # with their four records carried in the log. The pre-cure law
+    # licensed both and waived their records (the record-override); the
+    # re-scoped expected universe recounts them.
+    votes = (
+        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
+        _vote("VOTE-0002", _AB_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
+        _vote("VOTE-0004", _AC_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0005", _AD_PAIR, PREFER_A),
+        _vote("VOTE-0006", _AD_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0007", _CD_PAIR, PREFER_B),
+        _vote("VOTE-0008", _CD_PAIR, PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0009", _BC_PAIR, PREFER_A),
+        _vote("VOTE-0010", _BC_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0011", _BD_PAIR, PREFER_A),
+        _vote("VOTE-0012", _BD_PAIR, PREFER_B, comparator_class="llm"),
+    )
+    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
+    vote_dicts = [
+        {
+            "vote_id": record.vote_id,
+            "run_id": record.run_id,
+            "pair": (record.pair.item_a, record.pair.item_b),
+            "winner": record.winner,
+            "comparator_id": record.comparator_id,
+            "comparator_class": record.comparator_class,
+            "supersedes": record.supersedes,
+        }
+        for record in votes
+    ]
+    derived = derive(frozenset(ids), 7, policy, vote_dicts)
+    assert derived.chain == ("b", "a", "d", "c")
+    assert derived.ask_order == (("a", "b"), ("a", "c"), ("a", "d"), ("c", "d"))
+    assert derived.re_asks == (("b", "c"), ("b", "d"))
+    assert derived.license_classes[("b", "c")] == "counted"
+    assert derived.license_classes[("b", "d")] == "tie-carried"
+    assert derived.sampled == frozenset()
+    assert "closure-licensed" not in set(derived.license_classes.values())
+    # THE RECOUNT AT THE DATUM (the record-override cured): the two
+    # converted pairs sit INSIDE the expected universe — their four
+    # records counted at full weighted 2, both classes carried — nothing
+    # licensed, nothing waived: the coverage's own maps the whole
+    # six-pair universe.
+    result = tally_votes(manifest, votes)
+    assert result.coverage_form == "spine-sampled-v1"
+    assert result.coverage.done is True
+    assert result.coverage.pair_counts == {
+        _AB_PAIR: 2,
+        _AC_PAIR: 2,
+        _AD_PAIR: 2,
+        _BC_PAIR: 2,
+        _BD_PAIR: 2,
+        _CD_PAIR: 2,
+    }
+    assert result.coverage.pair_class_counts == {
+        "a|b": {"human": 1, "llm": 1},
+        "a|c": {"human": 1, "llm": 1},
+        "a|d": {"human": 1, "llm": 1},
+        "b|c": {"human": 1, "llm": 1},
+        "b|d": {"human": 1, "llm": 1},
+        "c|d": {"human": 1, "llm": 1},
+    }
+    # The marked pair's recount honest — the 1-1's two opposite verdicts
+    # the symmetric contributions (one win and one loss each), never a
+    # TIE verdict: the tie_carried pair counted at the record, inside
+    # the datum maps above.
+    assert result.tie_carried == (("b", "d"),)
+    assert result.per_item_ties == {"a": 0, "b": 0, "c": 0, "d": 0}
+    # The strict converted verdict's real edges at the score layer: b's
+    # two (b, c) wins and c's six losses recounted, c ranked last — the
+    # recount the score's own input.
+    assert result.per_item_wins == {"a": 5, "b": 4, "c": 0, "d": 3}
+    assert result.per_item_losses == {"a": 1, "b": 2, "c": 6, "d": 3}
+    assert result.ranked_groups == (("a",), ("b",), ("d",), ("c",))
```

THE BAR: zero new ignores — no noqa anywhere in the added bytes; every construct the landed arcs' own forms (ARC 1-3's manifest/policy/vote_dicts/derive idiom, the frozenset() comparison at test_policy.py's precedent, the multiline dict asserts at the file's own :105-120); ruff select-ALL clean by construction (line-length 120 held; the tests' named rulings S101/PLR2004/PLR0913 the only entries in play); pyright strict clean by construction. The suite's count moves at the patch's own act — the brief's §6/§7 fence the builder's read-back, never this seat's.

— togo (統合), the integration seat; the diff the collaborator's surface at the packet's gate, the ruling never this seat's act.
## Reported by togo — 2026-12-02T05:03:27Z

ARC 5 of 5 — test_reduced_tally_emits_at_tie_structure (togo; packet synthesize/tie-arcs-b; route prioritree-decision-optimization; the tie-cure build's tally arcs, tie-cure.md §6's tally half's fifth/last; 2026-12-01): the END-TO-END CURE — a RUN-0008-shaped miniature where the reduced tally EMITS whole, where the pre-cure law licensed the unpathed and refused. AUTHORING ONLY held: no file writes, no code edits, no runs — the two reads (the brief §6's tally half; test_tally.py's tail at 955, ARC 4's closing asserts) and this report the flight's whole cargo.

THE CRAFT (n=5, ids a-e, seed 7, s=1, hand-simulated at the landed seam's true bytes — derivation.py's spine/adjacency/conversion/draw, tally.py's waiver/expected-set/bidirectional validator/emission): the spine settles (a, b, c, d, e) at four corroborated probes — (a,b),(a,c),(b,d),(c,e), every chain item losing its probe. THE LICENSED PATHED: the license-time graph (a→b, a→c, b→d, c→e) gives reach(a) the whole chain — (a,d) and (a,e) closure-licensed, the seed-7 s=1 draw sampling (a,d) (verify-sampled, its agreeing unanimous record RECOUNTED inside the expected universe) while (a,e) survives closure-licensed (its unanimous record WAIVED — the closure-licensed class ALONE, never inside the coverage's counts). THE TIE-CARRIED UNPATHED: the four never-probed pairs all convert — (b,c) and (d,e) each a counted 1-1 ("tie-carried", the record's own "indistinguishable"), (b,e) and (c,d) strict 2-0s ("counted", their records re-entering counting); the validator's arm (i) green ((a,e) pathed at the chain direction over the counted graph), arm (ii) green (reach(b)={b,d} carries no c; reach(d)={d} carries no e). THE EMISSION: coverage_form "spine-sampled-v1", tie_carried (("b","c"),("d","e")), the nine expected pairs all at 2 human+llm, the waived (a,e) absent from pair_counts, the hand-computed maps (a 6/0, b 3/5, c 5/3, d 1/7, e 3/3, ties all zero), ranked_groups (("a",),("c",),("e",),("b",),("d",)) — the exact-rational scores 1, 5/8, 1/2, 3/8, 1/8 — cycle (), the whole emits.

THE DIFF — 99 lines (2 file headers, 1 hunk header, 3 context, 93 added), ONE hunk at the file's true end (line 955), the context bytes byte-exact, the counts exact (post-image 96 = context 3 + added 93):

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -953,3 +953,96 @@
     assert result.per_item_wins == {"a": 5, "b": 4, "c": 0, "d": 3}
     assert result.per_item_losses == {"a": 1, "b": 2, "c": 6, "d": 3}
     assert result.ranked_groups == (("a",), ("b",), ("d",), ("c",))
+
+
+def test_reduced_tally_emits_at_tie_structure() -> None:
+    """The end-to-end cure at a RUN-0008-shaped miniature — the reduced tally emits where the old form refused."""
+    ids = ("a", "b", "c", "d", "e")
+    manifest = dataclasses.replace(
+        _manifest(ids),
+        ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
+    )
+    # The RUN-0008-shaped miniature, whole: the spine settles (a, b, c, d, e)
+    # at four corroborated probes — (a, b), (a, c), (b, d), (c, e) — the
+    # license-time graph paths (a, d) and (a, e), the seed-7 s=1 draw
+    # sampling (a, d) (verify-sampled, its agreeing record recounted) while
+    # (a, e) stays closure-licensed (its unanimous record waived — the
+    # waiver covers the closure-licensed class ALONE). The tie structure
+    # rides the four never-probed pairs, none of which paths: (b, c) and
+    # (d, e) each a counted 1-1 ("tie-carried", the record's own
+    # "indistinguishable"), (b, e) and (c, d) strict ("counted", their
+    # records re-entering counting). The pre-cure law licensed the unpathed
+    # four and waived their records — dressed licenses the old form refused;
+    # the cure converts them into the ask-set and the tally EMITS.
+    votes = (
+        _vote("VOTE-0001", _AB_PAIR, PREFER_A),
+        _vote("VOTE-0002", _AB_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0003", _AC_PAIR, PREFER_A),
+        _vote("VOTE-0004", _AC_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0005", _BD_PAIR, PREFER_A),
+        _vote("VOTE-0006", _BD_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0007", _CD_PAIR, PREFER_A),
+        _vote("VOTE-0008", _CD_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0009", Pair(item_a="c", item_b="e"), PREFER_A),
+        _vote("VOTE-0010", Pair(item_a="c", item_b="e"), PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0011", _AD_PAIR, PREFER_A),
+        _vote("VOTE-0012", _AD_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0013", Pair(item_a="a", item_b="e"), PREFER_A),
+        _vote("VOTE-0014", Pair(item_a="a", item_b="e"), PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0015", _BC_PAIR, PREFER_B),
+        _vote("VOTE-0016", _BC_PAIR, PREFER_A, comparator_class="llm"),
+        _vote("VOTE-0017", Pair(item_a="b", item_b="e"), PREFER_B),
+        _vote("VOTE-0018", Pair(item_a="b", item_b="e"), PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0019", Pair(item_a="d", item_b="e"), PREFER_A),
+        _vote("VOTE-0020", Pair(item_a="d", item_b="e"), PREFER_B, comparator_class="llm"),
+    )
+    policy = AskPolicy(kind="binary-insertion-spine", s=1, seed=7, manifest_order=ids)
+    vote_dicts = [
+        {
+            "vote_id": record.vote_id,
+            "run_id": record.run_id,
+            "pair": (record.pair.item_a, record.pair.item_b),
+            "winner": record.winner,
+            "comparator_id": record.comparator_id,
+            "comparator_class": record.comparator_class,
+            "supersedes": record.supersedes,
+        }
+        for record in votes
+    ]
+    derived = derive(frozenset(ids), 7, policy, vote_dicts)
+    assert derived.chain == ("a", "b", "c", "d", "e")
+    assert derived.ask_order == (("a", "b"), ("a", "c"), ("b", "d"), ("c", "e"))
+    assert derived.license_classes[("a", "e")] == "closure-licensed"
+    assert derived.license_classes[("a", "d")] == "verify-sampled"
+    assert derived.license_classes[("b", "c")] == "tie-carried"
+    assert derived.license_classes[("b", "e")] == "counted"
+    assert derived.license_classes[("c", "d")] == "counted"
+    assert derived.license_classes[("d", "e")] == "tie-carried"
+    assert derived.sampled == frozenset({("a", "d")})
+    assert derived.re_asks == (("b", "c"), ("b", "e"), ("c", "d"), ("d", "e"))
+    # THE EMISSION — the reduced tally emits whole where the pre-cure law
+    # refused: the closure-licensed (a, e) pathed at the chain direction
+    # (arm i green), the tie-carried pairs unpathed (arm ii green).
+    result = tally_votes(manifest, votes)
+    assert result.coverage_form == "spine-sampled-v1"
+    assert result.coverage.done is True
+    assert result.tie_carried == (("b", "c"), ("d", "e"))
+    # The closure-licensed pair's record WAIVED — the waiver's re-scoped
+    # law — never inside the coverage's own counts.
+    assert Pair(item_a="a", item_b="e") not in result.coverage.pair_counts
+    assert result.coverage.pair_counts == {
+        _AB_PAIR: 2,
+        _AC_PAIR: 2,
+        _AD_PAIR: 2,
+        _BC_PAIR: 2,
+        _BD_PAIR: 2,
+        Pair(item_a="b", item_b="e"): 2,
+        _CD_PAIR: 2,
+        Pair(item_a="c", item_b="e"): 2,
+        Pair(item_a="d", item_b="e"): 2,
+    }
+    assert result.per_item_wins == {"a": 6, "b": 3, "c": 5, "d": 1, "e": 3}
+    assert result.per_item_losses == {"a": 0, "b": 5, "c": 3, "d": 7, "e": 3}
+    assert result.per_item_ties == {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0}
+    assert result.ranked_groups == (("a",), ("c",), ("e",), ("b",), ("d",))
+    assert result.coverage.cycle == ()
+```

THE BAR: zero new ignores — no noqa anywhere in the added bytes; the tree's idiom held (ARC 1-4's manifest/policy/vote_dicts/derive forms, the inline Pair at the five-id pairs per the ARC 2 precedent, the two-blank separator, the one-line test docstring, every line within the 120 fence). The five tally arcs now whole — the suite's count move and the fence's read-backs jikko's at the build, never this seat's.

— togo (統合), the integration seat; the diff the collaborator's surface at the packet's gate, the ruling never this seat's act.
## Reported by togo — 2026-12-02T05:38:07Z

ARC 5 CONTENT FIX — the fixture's votes adjusted: VOTE-0018's winner PREFER_B → PREFER_A (the (b, e) counted 1-1), the asserts corrected to the TRUE trace — chain (a, c, e, b, d), the never-probed (d, e) tie-carried and marked, the reduced tally EMITTING. (The prior flight's return died empty at the transport seam; this filing the correction's landing.)

THE RE-TRACE (the probe's datum held, byte-confirmed at the suite read-back — 31 green, the arc red at tests/test_tally.py:1013): the landed fixture through the binary-insertion spine at its true bytes settles (a, c, e, b, d) — c's insertion into [a, b] probes (b, c) at mid=1 FIRST (never (a, c)), the counted 1-1 tie-placing c LEFT of b; e then lands left of b at its own (b, e) verdict. The authored trace is algorithmically unreachable: the intended chain (a, b, c, d, e) with (b, c)/(d, e) unprobed tie-carried cannot exist (e landing right of d REQUIRES probing (d, e), a tie there forcing e left; the four-probe ask_order never the spine's mid-probe form) — the intended-chain alternative route CLOSED.

THE AUTHORING CALL (the intent the bar): at the fixture AS LANDED the true trace closure-licenses all three never-probed pairs — (d, e) pathed e→b→d over the strict (b, e) verdict — leaving tie_carried == () and re_asks == (): the arc's namesake marking would vanish, the test weakened. The minimal intent-holding adjustment is ONE vote: VOTE-0018 → PREFER_A makes (b, e) a counted 1-1 (the (b, c) shape), the chain and ask_order UNCHANGED at the datum, e left edge-less at the license-time graph — the never-probed (d, e) unpathed, converting "tie-carried" riding re_asks. THE INTENT HELD WHOLE: the licensed (a, d)/(a, e) pathed (arm i green), the tie-carried (d, e) unpathed (arm ii green), the tally EMITS with tie_carried ((d, e),) marked, the waived (a, e) absent from the coverage's own counts.

THE GROUNDING (no claim without evidence): the seed-7 s=1 draw over the sorted closure set [(a, d), (a, e)] is the identity permutation (calculate shuffle seed 7 — the KAT-pinned random.Random parity) → sampled {(a, d)} verify-sampled, its agreeing record recounted — the same draw pinned at the passing test_validator_demand_assertion_direction (:782); the emission hand-computed at the recount: the nine expected pairs each 1 human + 1 llm (the flipped VOTE-0018 the (b, e) llm vote), wins a 6 / b 4 / c 5 / d 1 / e 2, losses a 0 / b 4 / c 3 / d 7 / e 4, per_item_ties all zero (the 1-1s never TIE verdicts), the exact-rational scores 1, 5/8, 1/2, 1/3, 1/8 → ranked_groups ((a,), (c,), (b,), (e,), (d,)), cycle (); the dispatch-fenced old fixture at :596-623 (test_validator_catches_dressed_license) red on its own later-piece cargo, never this hunk's.

THE DIFF — ONE modify hunk at the arc's region (the landed bytes), the context byte-exact, TRUE INDENTATION, the counts exact (pre-image -962,87 = 65 context + 22 removed; post-image +962,89 = 65 context + 24 added):

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -962,87 +962,89 @@
         _manifest(ids),
         ask_policy={"kind": "binary-insertion-spine", "s": 1, "seed": 7},
     )
-    # The RUN-0008-shaped miniature, whole: the spine settles (a, b, c, d, e)
-    # at four corroborated probes — (a, b), (a, c), (b, d), (c, e) — the
-    # license-time graph paths (a, d) and (a, e), the seed-7 s=1 draw
-    # sampling (a, d) (verify-sampled, its agreeing record recounted) while
-    # (a, e) stays closure-licensed (its unanimous record waived — the
-    # waiver covers the closure-licensed class ALONE). The tie structure
-    # rides the four never-probed pairs, none of which paths: (b, c) and
-    # (d, e) each a counted 1-1 ("tie-carried", the record's own
-    # "indistinguishable"), (b, e) and (c, d) strict ("counted", their
-    # records re-entering counting). The pre-cure law licensed the unpathed
-    # four and waived their records — dressed licenses the old form refused;
-    # the cure converts them into the ask-set and the tally EMITS.
+    # The RUN-0008-shaped miniature, whole: the spine settles (a, c, e, b, d)
+    # at seven probes — (a, b), (b, c), (a, c), (c, d), (b, d), (b, e),
+    # (c, e) — the counted 1-1s (b, c) and (b, e) tie-placing c and e left
+    # of b, neither 1-1 contributing a license-time edge (the tie ⇒
+    # no-edge law). That graph paths (a, d) and (a, e), the seed-7 s=1
+    # draw sampling (a, d) (verify-sampled, its agreeing record recounted)
+    # while (a, e) stays closure-licensed (its unanimous record waived —
+    # the waiver covers the closure-licensed class ALONE). The
+    # never-probed (d, e) — e's license-graph reach e alone, no strict
+    # verdict leaving it — never licenses and converts "tie-carried" (the
+    # record's own "indistinguishable"), riding re_asks. The pre-cure law
+    # licensed the unpathed pair and waived its record — a dressed license
+    # the old form refused; the cure converts it into the ask-set and the
+    # tally EMITS.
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
-        _vote("VOTE-0018", Pair(item_a="b", item_b="e"), PREFER_B, comparator_class="llm"),
+        _vote("VOTE-0018", Pair(item_a="b", item_b="e"), PREFER_A, comparator_class="llm"),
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
-    assert derived.chain == ("a", "b", "c", "d", "e")
-    assert derived.ask_order == (("a", "b"), ("a", "c"), ("b", "d"), ("c", "e"))
+    assert derived.chain == ("a", "c", "e", "b", "d")
+    assert derived.ask_order == (("a", "b"), ("b", "c"), ("a", "c"), ("c", "d"), ("b", "d"), ("b", "e"), ("c", "e"))
     assert derived.license_classes[("a", "e")] == "closure-licensed"
     assert derived.license_classes[("a", "d")] == "verify-sampled"
-    assert derived.license_classes[("b", "c")] == "tie-carried"
+    assert derived.license_classes[("b", "c")] == "counted"
     assert derived.license_classes[("b", "e")] == "counted"
     assert derived.license_classes[("c", "d")] == "counted"
     assert derived.license_classes[("d", "e")] == "tie-carried"
     assert derived.sampled == frozenset({("a", "d")})
-    assert derived.re_asks == (("b", "c"), ("b", "e"), ("c", "d"), ("d", "e"))
+    assert derived.re_asks == (("d", "e"),)
     # THE EMISSION — the reduced tally emits whole where the pre-cure law
     # refused: the closure-licensed (a, e) pathed at the chain direction
-    # (arm i green), the tie-carried pairs unpathed (arm ii green).
+    # (arm i green), the tie-carried pair unpathed (arm ii green).
     result = tally_votes(manifest, votes)
     assert result.coverage_form == "spine-sampled-v1"
     assert result.coverage.done is True
-    assert result.tie_carried == (("b", "c"), ("d", "e"))
+    assert result.tie_carried == (("d", "e"),)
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
-    assert result.per_item_wins == {"a": 6, "b": 3, "c": 5, "d": 1, "e": 3}
-    assert result.per_item_losses == {"a": 0, "b": 5, "c": 3, "d": 7, "e": 3}
+    assert result.per_item_wins == {"a": 6, "b": 4, "c": 5, "d": 1, "e": 2}
+    assert result.per_item_losses == {"a": 0, "b": 4, "c": 3, "d": 7, "e": 4}
     assert result.per_item_ties == {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0}
-    assert result.ranked_groups == (("a",), ("c",), ("e",), ("b",), ("d",))
+    assert result.ranked_groups == (("a",), ("c",), ("b",), ("e",), ("d",))
     assert result.coverage.cycle == ()
```

— togo (統合), the integration seat; the diff's apply and the suite's green the build's, the ruling never this seat's act.
## Reported by togo — 2026-12-02T05:51:10Z

AMENDMENT 1 of 2 — the dressed-license fixture's expected byte (togo; packet synthesize/tie-arcs-b; the tie-cure build's amendment authoring, the brief §6's first named amendment; 2026-12-02). AUTHORING ONLY held: no file writes, no code edits, no runs — the reads and this report the flight's whole cargo.

THE GROUND, at the ledger's own bytes: the fixture's true failure (jikko's apply records, .junro/packets.jsonl:172/:176/:178) is the COVERAGE GATE's byte, never the validator's — the path-certificate law CONVERTS (g, h) (h edge-less at the license-time graph, the pair downstream of h's tie placement riding re_asks "counted"), the validator's arms green, the gate refusing at the unvoted expected pairs. A byte-only amendment leaves the fixture red at the gate's expected; the intent — a licensed pair with no counted-graph path refused at the dressed-license arm — demands the craft re-grounded at the one seam where the license-time graph and the counted graph diverge: THE RUN FILTER (the derivation's scoped verdicts read the raw log, tally.py :658-674; the counting pass reads the manifest's run alone, :197).

THE RE-CRAFT (minimal, ONE record, the ARC-5 content-fix precedent's own form): VOTE-0012 on (f, h) PREFER_B at run_id RUN-0002 — the probe's scoped verdict "b" places h left of f (a new-item win; the chain UNCHANGED at a > b > c > d > h > e > f > g, the unvoted (e, h) probe placing h left of e) and grants the license-time graph h's lone out-edge h→f, so reach(h) = {f, g} carries g: (g, h) closure-licensed at the chain direction — the SAME fifteen-pair licensed list as the pre-cure law (all fifteen verified: reach(a)/reach(b)/reach(c)/reach(d)/reach(e) unchanged, (g, h) via the new edge), the same seed-11 shuffle, (g, h) surviving the draw as the old green bytes proved. The counted graph (the manifest's run alone, the foreign-run record dropped) carries NO h-edge: reach(h) = {h}, the licensed pair UNPATHED — the dressed license, the validator's arm (i) refusing at :407-415 BEFORE the gate (:700-702).

THE ASSERTS: the expected byte re-ruled to the ruled bidirectional form (the validator's own bytes :409-412, the landed arcs' parenthesized idiom at tests/test_tally.py:722-725); found UNCHANGED, verified at the validator's true format (:399-401 — "dressed licenses (unpathed): (g, h)", the pair canonical id-sorted, the lone section); next_action UNCHANGED, byte-identical (:414). The comment touched only where the craft's truth demands: the "last two probes unvoted" claim (the (f, h) probe now carries the foreign-run verdict) and the dressed license's mechanism (the license-time edge the counted graph never carries).

THE DIFF (apply-ready, ONE hunk, the context byte-exact against the read, TRUE INDENTATION, the header's counts exact — pre-image 25 = 3+4+12+3+1+2, post-image 30 = 3+5+12+1+3+4+2):

```diff
--- a/tests/test_tally.py
+++ b/tests/test_tally.py
@@ -599,25 +599,30 @@
         _manifest(["a", "b", "c", "d", "e", "f", "g", "h"]),
         ask_policy={"kind": "binary-insertion-spine", "s": 10, "seed": 11},
     )
-    # The spine's eleven probe votes settle the chain a > b > c > d > h > e > f > g
-    # — h placed left of e by the deterministic tie law (its last two probes
-    # unvoted), so h carries no counted edge out while the never-asked pair
-    # (g, h) survives the seed-11 draw closure-licensed: a dressed license.
+    # The spine's eleven in-run probe votes settle the chain a > b > c > d > h > e > f > g
+    # — h placed left of f by the (f, h) probe's foreign-run verdict and left of e by
+    # the tie law (its last probe unvoted), so h's lone license-time edge out rides the
+    # foreign-run record the counted graph never carries while the never-asked pair
+    # (g, h) survives the seed-11 draw closure-licensed: a dressed license.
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
+        dataclasses.replace(_vote("VOTE-0012", Pair(item_a="f", item_b="h"), PREFER_B), run_id="RUN-0002"),
     )
     with pytest.raises(TallyRefusedError) as exc_info:
         tally_votes(manifest, votes)
-    assert exc_info.value.expected == "every closure-licensed pair pathed in the counted graph"
+    assert exc_info.value.expected == (
+        "every closure-licensed pair pathed in the counted graph and no tie-carried pair pathed "
+        "(the license's assertion direction — the chain-earlier reaches the chain-later)"
+    )
     assert exc_info.value.found == "dressed licenses (unpathed): (g, h)"
     assert exc_info.value.next_action == "a validator failure is a derivation bug — never cured by voting"
```

THE BAR: zero new ignores (none owed); every line within the 120 fence (the vote line at 107); the tree's idiom held (the :443 dataclasses.replace(_vote(...)) one-line precedent, the inline Pair at the non-constant pairs, the landed arcs' expected-assert form); one file, one hunk, the found/next_action asserts byte-identical. — togo (統合), the integration seat; AMENDMENT 2 (the spine DONE arc at :627-657) the next flight's; the diff's apply and the suite's green jikko's at the build.
## Reported by togo — 2026-12-02T05:57:10Z

AMENDMENT 2 of 2 — MOOT, the spine DONE arc's expected breakage never materialized: the arc green at the cured tree, its standing bytes already the cured law's true form at the tie-free fixture (togo; packet synthesize/tie-arcs-b; the tie-cure build's amendment authoring, the brief §6's second named amendment; 2026-12-02). AUTHORING ONLY held — no file writes, no code edits, no runs; the reads and this report the flight's whole cargo. NO DIFF OWED: the no-op priced, the reason carried whole.

THE TARGET, at the bytes: the spine DONE arc — test_gate_rescoped_universe, tests/test_tally.py — the region :627-657 in the pre-append numbering (the arc's spine half: the fixture from the docstring through the coverage-datum asserts, the def at the pre-append :626; the current :632-662 at AMENDMENT 1's +5 hunk shift @@ -599,25 +599,30 @@; the arc whole :631-679): the policy-keyed run's tally-side DONE twin — the gate passing at the counted universe (the four corroborated spine probes + the seed-7 s=1 draw's (a, c) verify-sample), the surviving closure-licensed (a, d) waived at the coverage's own maps, coverage.done True, the legacy half byte-identical at full-v1.

THE GROUND, at the ledger's own bytes: the brief's cross-piece seam named the arc's item — the coordinator's state record (packets.jsonl:162): "the spine DONE arc :627-657 rides the old licensed universe — both fail until piece C's amendments"; the red-window ruling the same (:163). The apply record named the deviation honestly (jikko, 2026-12-02T04:26:00Z): "The second stated known failure — the spine DONE arc (the old licensed universe, piece C's amendment) — did NOT fail: it passed, a deviation from the stated two-known-failures expectation" — the arc green at every subsequent probe (04:36:58 / 04:44:41 / 04:54:01 / 05:05:04 / 05:39:48), the file's final state after AMENDMENT 1's landing "33 passed, 0 failed" (05:52:01Z), the arc untouched throughout.

THE REASON (the pricing, the arc's bytes read whole at this hand): the fixture is TIE-FREE — every probe a corroborated strict prefer-a, the chain (a, b, c, d) aligned with the id order — and the cure is ADDITIVE at tie-free shapes by the brief's own law (§3a: the marking "EMPTY at the legacy form and at tie-free policy-keyed runs"). At the landed path-certificate bytes the license-time graph carries a→b, b→c, b→d, c→d (the probes' strict scoped edges), reach(a) = {b, c, d} — the never-probed (a, d) PATHS at the CHAIN direction (earlier a, later d) and stays CLOSURE-LICENSED exactly as the arc's bytes assert: nothing downstream of a tie placement exists to convert, re_asks empty, the expected universe the same five pairs, the validator's arm (i) green at the assertion's direction, arm (ii) vacuous (no tie-carried pair exists at the shape), the additive tie_carried datum () — THE OLD LICENSED UNIVERSE IS THE NEW ONE AT THIS FIXTURE. The passing itself the proof: had (a, d) converted, the gate would refuse at its absent records (the zero-coverage leg — the dressed-license fixture's own pre-amendment failure the symmetric witness); had it licensed unpathed, the validator's arm (i) would refuse — neither fired at any probe.

THE PRICING: MOOT — the expected breakage never materialized; the brief's intent (the arc green and truthful at the cured tree) ALREADY SATISFIED by the standing bytes. The amendment closes as a NO-OP: no diff authored, the arc never touched, nothing owed at the build for this item. The §10 read-back ("the amended arcs' new bytes confirmed") reduces to AMENDMENT 1's bytes at this packet; this item's record the deviation itself, named at the apply record and carried here. THE SESSION-DONE-STRING ARC distinguished (never this packet's cargo): test_session.py's test_done_signal_rescoped_string asserts session.py's DONE signal — its breakage rides the §3e wording's own landing (session.py:319-321, the ten-file patch's session piece), never these test_tally.py amendments.

— togo (統合), the integration seat; the amendment authoring WHOLE (1 real — the dressed-license fixture's re-craft, landed green within the 33; 1 moot — this no-op, priced at the record); the build's remaining cargo (the floor at 546, the four-surface fence, kensho's verify at G-TIE-CURE, the re-fire at G-REFIRE) never this seat's act.
