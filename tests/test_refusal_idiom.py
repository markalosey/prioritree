# Copyright (C) 2026 Mark Losey. All rights reserved.
"""The refusal-idiom unit's tests — the two arcs (refusal-idiom-brief §2-§3).

Purpose: guard the refusal grammar's construction vocabulary — the audit guarantee
"grep for refuse( and you have audited the entire failure vocabulary" made
mechanical (the source scan, the fence drawn) and the keyword-only sentinel
pinned per class (the parametrized positional rejection).
Refuses when: never — the arcs assert, never gate.
Re-run: deterministic — the scan reads the tree's own source bytes; the pin
constructs at the binding, never the store (no file written, no door touched).
Touches: nothing — the scan READS src/prioritree only (never tests/); the pin
constructs refusal classes in-process.
Provenance: refusal-idiom-brief §2-§3, packet synthesize/refusal-idiom, route
prioritree-error-teaching, 2026-11-29 session; the design synthesis §1/§3
(reports/synthesize/error-design.md); the census (reports/research/refusal-census.md).
"""

import re
from pathlib import Path
from typing import Final

import pytest

from prioritree.key_store import KeyStoreRefusedError
from prioritree.key_verify import KeyScopeError, KeyVerifyError
from prioritree.registry import RegistryRefusedError
from prioritree.run_store import StoreRefusedError
from prioritree.tally import TallyRefusedError
from prioritree.votes import SupersedeRefusedError, VotesRefusedError
from prioritree.web import CsrfRefusedError

# The refusal family — the one vocabulary home the scan and the pin both cite.
_FAMILY: Final[tuple[type[Exception], ...]] = (
    RegistryRefusedError,
    VotesRefusedError,
    SupersedeRefusedError,
    TallyRefusedError,
    StoreRefusedError,
    KeyStoreRefusedError,
    KeyVerifyError,
    KeyScopeError,
    CsrfRefusedError,
)


def test_refusal_vocabulary_complete() -> None:
    """The source scan asserts the refusal vocabulary closed at the nine — any tenth class fails with its name.

    The fence: IN the nine family classes; OUT the excluded kin, each with its reason —
    ExhaustedQueue (the DONE signal, never a refusal, the N818 law), the two import-time
    RuntimeErrors (web.py's secret + SessionMiddleware guards: stdlib carriers, pre-surface,
    the three-part text never a family constructor), the pydantic ValueError (the substrate's
    grammar), the internal guard raises (never stranger-facing). The scope src/prioritree only,
    never tests/ — the pin's own positional constructions are the rejection proofs.
    """
    home = Path(__file__).resolve().parents[1] / "src" / "prioritree"
    pattern = re.compile(rf"\b({'|'.join(cls.__name__ for cls in _FAMILY)})\s*\(")
    found: set[str] = set()
    for source in sorted(home.rglob("*.py")):
        found.update(pattern.findall(source.read_text(encoding="utf-8")))
    expected = {cls.__name__ for cls in _FAMILY}
    assert found == expected, (
        f"the refusal vocabulary not closed: unexpected={sorted(found - expected)}, missing={sorted(expected - found)}"
    )


@pytest.mark.parametrize(
    "cls",
    [
        RegistryRefusedError,
        VotesRefusedError,
        SupersedeRefusedError,
        TallyRefusedError,
        StoreRefusedError,
        KeyStoreRefusedError,
        KeyVerifyError,
        KeyScopeError,
        CsrfRefusedError,
    ],
)
def test_refusal_constructors_reject_positional(cls: type[Exception]) -> None:
    """Each family constructor rejects positional construction — the sentinel's binding TypeError the guard."""
    with pytest.raises(TypeError) as info:
        cls("expected", "found", "next_action")
    assert "positional argument" in str(info.value)
