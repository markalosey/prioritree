<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — validate/channel

**Route:** prioritree-publish (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T19:03:12Z |
| 2 | report | kensho | 2026-11-28T19:05:28Z |
## Reported by kensho — 2026-11-28T19:05:28Z

kensho, validate/channel — 2026-11-28: the independent verification of build/channel's two file-units, at my own instruments and my own reads, the zero-errors/zero-warnings bar. VERDICT: GREEN — every cure served, no divergence found, the pin's residual named and priced.

§1 THE INSTRUMENTS RE-RUN (my own runs — never the build's word):
- THE SUITE (the tree's own way): "490 passed in 43.61s" — the 490 expected, held.
- THE LINT ACT (ruff): "uv run ruff check src/ tests/" → "All checks passed!" — zero findings.
- THE TYPECHECK ACT (pyright): "uv run pyright" → "0 errors, 0 warnings, 0 informations" — 0/0/0.
- THE YAML'S OWN VALIDITY at my read (publish.yml whole, 47 lines): the structure valid — the on/push/tags/jobs nesting, 2-space consistent indentation, the keys' legal forms (runs-on, permissions, steps, uses, with, name, run, needs, environment), the `run: |` block scalar correctly indented, the tags list form `- "v*"`; the same `on:` form as ci.yml's standing.

§2 THE NINE CURES AT THE BYTES (.github/workflows/publish.yml, read whole at my read):
1. THE TAG-ONLY TRIGGER — VERIFIED at :1-4: `on: push: tags: ["v*"]` ONLY; no branches, no PR, no cron, no workflow_dispatch anywhere in the file.
2. THE FLOOR AT CONTENTS:READ ALONE — VERIFIED at :7-10: the floor job's own permissions block at `contents: read`, no id-token; the steps mirror ci.yml's floor byte-for-byte (checkout@v6, setup-uv@v10.3.3 + enable-cache: auto, make lint, make test, make typecheck).
3. NEEDS: FLOOR — VERIFIED at :24: `needs: floor` gates the publish.
4. THE PUBLISH JOB'S OWN PERMISSIONS BLOCK — VERIFIED at :27-29: `contents: read` + `id-token: write` job-scoped; NO workflow-level permissions block anywhere in publish.yml; ci.yml UNTOUCHED at my read (:13-14 workflow-level contents: read, floor + codeql jobs, no id-token anywhere).
5. ENVIRONMENT: PYPI — VERIFIED at :26: the protected-environment name.
6. THE TAG==FIELD ASSERT — VERIFIED at :33-41: the grep form `grep -m1 '^version = ' pyproject.toml` reads the version FIELD (the first match IS pyproject:3's `version = "0.1.0"`, verified at my read — the read form robust to line shifts, exactly as the build named); the `${GITHUB_REF_NAME#v}` derivation; the refusal's `exit 1` with the message at stderr — fails closed and loudly.
7. THE FRESH IN-RUN BUILD — VERIFIED at :42-43: `uv build` at the publish job's own moment; the stale dist/ never shipped — `.gitignore:14` carries `dist/` (gitignored, never in the checkout), the build fresh at the job.
8. THE PINNED ACTION — VERIFIED at :45: `pypa/gh-action-pypi-publish@release/v1`; the ruling at §5.
9. THE ATTESTATIONS — VERIFIED at :46-47: `attestations: true` — the OIDC-only PEP 740 form.
THE REGISTRATION-ORDER LAW — VERIFIED at PUBLISHING.md's own text: §1's heading "before the workflow lands on main" + the ordering law told at :23-25 ("this act lands BEFORE the workflow file reaches main — the claim window is empty until the file exists; the registration binds the filename string ahead of it").

§3 THE RUNBOOK AT THE BYTES (PUBLISHING.md whole, 84 lines) — the six acts in order, VERIFIED:
1. THE REGISTRATION (:8-25): the page `pypi.org/manage/account/publishing/`; the five fields exactly — prioritree / markalosey / prioritree / publish.yml / pypi (the table at :13-19); the GitHub twin (the `pypi` environment + required reviewers); the ordering law told.
2. THE USERNAME'S SUPPLY (:27-33): the collaborator's own knowledge, carried by no record in this tree; the Maintainers read-back chain (name → page → repo → author → account).
3. THE 2FA (:35-39): the standing mandate, PyPI's own — no upload without it.
4. THE TAG'S PUSH (:41-51): the exact form `git tag v0.1.0 && git push origin v0.1.0` (:43-45); minted from the field; fired only after the metadata + flip units green.
5. THE APPROVAL CLICK (:53-57): the environment's required reviewer, the second human hand.
6. THE GITHUB RELEASE (:59-63): cut at the tag, the record's own story at the notes, never an empty auto-generated body.
THE PLUS THREE — VERIFIED: the free-tier truth $0 told (:65-69); the immutable law (:71-77 — the first number permanent, the yank a hiding never a deletion, cured only forward); the honest statement's link RESOLVING (:79-84 → the store's publish-design.md, read at my read — §3 IS the honest statement's home).

§4 THE FREE-TIER BAR — VERIFIED: both jobs at `runs-on: ubuntu-latest` (:8, :25) — the free public runner, no paid tier anywhere (no larger/self-hosted/GPU forms); the OIDC's trust whole — the id-token: write grant job-scoped at the publish job alone, the floor job's own block at contents: read (the compromised-dependency class closed at the grant tier), ci.yml untouched.

§5 THE PIN'S RULING — the trade named, the design's own weight the ruling: `@release/v1` is the pypa org's own v1 release branch — a MOVING ref, the residual jikko named honestly. The design's cure 8 refuses the FLOATING class (the default-branch door, `@main`); it never demanded the digest form. The alternative priced: a numbered tag freezes the bytes but is unverifiable from this seat (no web — the number could not be named truthfully), still tag-mutable in principle, and stalls the fix flow (a security fix waits on a manual re-pin); the commit-SHA form — the true immutable pin — same unverifiability, the same re-pin burden. release/v1 takes the pypa org's own custody with fixes flowing, and the required reviewer + the protected environment stand at every run regardless. RULED: SERVED at the design's own weight, the residual named, never papered.

§6 THE FENCE — VERIFIED: the workflows census exactly ci.yml + publish.yml (nothing else); PUBLISHING.md NEW at the root; ci.yml untouched at my read (the flip unit's landed state standing, ci.yml:26's 490 byte); pyproject:3 `version = "0.1.0"` standing — the assert's source. The platform-side acts (the registration itself, the environment creation, the 2FA) remain the collaborator's hands — named in the runbook, never assumed by the seats; this seat verifies the tree's bytes, the platform's state unverifiable from here and named honestly.

THE VERDICT: GREEN — the nine cures served at the bytes, the registration-order law told at the runbook's own text, the six acts whole, the free-tier bar held, the pin's residual ruled at the design's weight; zero errors, zero warnings at every instrument. The never-empty law held.
