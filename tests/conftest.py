# Copyright (C) 2026 Mark Losey. All rights reserved.
"""The cycle's teaching conftest — the service-first pre-import + the record redirect.

The web<->service import cycle (web.py:74-75 <-> service.py:729) resolved
AT COLLECTION: importing service first binds app above the tail's web
import, so every single-module run is green (FR-MEM-0045's cheap shape);
the conftest TEACHES, never cures — the cycle stands, the lazy restructure
the root cure (FR-MEM-0045 earned-later standing).
The record redirect (refusal-record-brief §3): an autouse fixture pointing
the refusal record's home at each test's tmp home — the suite's assertion
sites construct refusals; unpatched, every floor run pollutes the real
.prioritree/refusals.jsonl.
"""

from pathlib import Path

import pytest

from prioritree.service import app as service_app

_ = service_app  # the bound name referenced — the side-effect import's honest form (F401 never firing live)


@pytest.fixture(autouse=True)
def _refusal_record_home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Redirect the refusal record's home to tmp — the suite's constructions never touch the real home.

    The record unit's load-bearing guard (refusal-record-brief §3): the suite's assertion
    sites construct refusals; unpatched, every floor run pollutes the real home. Returns
    the redirected path — the record's arcs read their lines here.
    """
    home = tmp_path / "refusals.jsonl"
    monkeypatch.setattr("prioritree.refusal_record._resolved_home", home)
    return home
