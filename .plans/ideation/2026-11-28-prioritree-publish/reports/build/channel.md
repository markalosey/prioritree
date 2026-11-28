<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — build/channel

**Route:** prioritree-publish (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T18:57:27Z |
| 2 | report | jikko | 2026-11-28T19:02:49Z |
## Reported by jikko — 2026-11-28T19:02:49Z

build/channel — jikko, 2026-11-28: both file-units landed; the floor run verbatim; the never-empty law held.
1. .github/workflows/publish.yml NEW, 47 lines, hyoka's nine cures; read back whole verbatim:
on:
  push:
    tags:
      - "v*"

jobs:
  floor:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v6
      - uses: astral-sh/setup-uv@v10.3.3
        with:
          enable-cache: auto
      - name: lint — ruff zero-findings
        run: make lint
      - name: test — pytest, the 490-suite
        run: make test
      - name: typecheck — pyright 0/0/0
        run: make typecheck

  publish:
    needs: floor
    runs-on: ubuntu-latest
    environment: pypi
    permissions:
      contents: read
      id-token: write
    steps:
      - uses: actions/checkout@v6
      - uses: astral-sh/setup-uv@v10.3.3
      - name: assert — the tag matches the version field
        run: |
          version="$(grep -m1 '^version = ' pyproject.toml | sed 's/^version = "\(.*\)"$/\1/')"
          tag="${GITHUB_REF_NAME#v}"
          echo "tag: ${GITHUB_REF_NAME} | pyproject version: ${version}"
          if [ "${version}" != "${tag}" ]; then
            echo "refused: the tag ${GITHUB_REF_NAME} does not match pyproject's version field (${version}) — the tag is minted from the field, never typed" >&2
            exit 1
          fi
      - name: build — fresh at the publish moment
        run: uv build
      - name: upload — the pinned pypa action, attestations on
        uses: pypa/gh-action-pypi-publish@release/v1
        with:
          attestations: true
2. PUBLISHING.md NEW at the root (84 lines), the six acts' heads verbatim: "## 1. THE PENDING-PUBLISHER REGISTRATION — before the workflow lands on main" / "## 2. THE USERNAME'S SUPPLY — the identity chain's maintainer link" / "## 3. THE 2FA — the standing mandate" / "## 4. THE TAG'S PUSH — the trigger" / "## 5. THE APPROVAL CLICK — the environment's required reviewer" / "## 6. THE GITHUB RELEASE — the record's own story"; the PLUS three carried: the free-tier truth ($0 throughout), the immutable law (the first number permanent, the yank a hiding never a deletion), the honest statement linked to the effort's record (publish-design.md §3).
3. THE FLOOR, the three acts verbatim: the suite — "490 passed in 43.32s" (the tree's own way, the 490 standing held); ruff — "All checks passed!"; pyright — "0 errors, 0 warnings, 0 informations".
4. Choices made: the action pinned at release/v1 (the release-tag form — a numbered tag unverifiable from this seat, no web at the hands); the assert reads the version FIELD (grep -m1 '^version = ') not a literal line-3 address — pyproject:3 today, robust to line shifts; the floor job carries its own contents: read block — NO workflow-level permissions anywhere in the file; ci.yml untouched (the fence held).
NOT done: the platform-side acts — the registration, the pypi environment + its required reviewers, the 2FA (the collaborator's hands, named in the runbook, never assumed by the seats); no tag pushed, no upload fired (the release unit's own sequence).
