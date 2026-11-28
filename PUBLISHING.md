# PUBLISHING — the publish runbook

The channel's six human acts, in order; the machine's side rides
[.github/workflows/publish.yml](.github/workflows/publish.yml) — the `v*`
tag-only trigger, the floor gate, the tag==field assert, the fresh in-run
build, the pinned upload at the protected `pypi` environment.

## 1. THE PENDING-PUBLISHER REGISTRATION — before the workflow lands on main

At the PyPI account's publishing page — `pypi.org/manage/account/publishing/` —
add the pending publisher, the fields exactly:

| Field | Value |
| --- | --- |
| PyPI project name | `prioritree` |
| Owner | `markalosey` |
| Repository | `prioritree` |
| Workflow filename | `publish.yml` |
| Environment name | `pypi` |

The GitHub twin, the same act: create the `pypi` environment at the repo's
settings (Settings → Environments) and set its required reviewers. THE
ORDERING LAW: this act lands BEFORE the workflow file reaches main — the
claim window is empty until the file exists; the registration binds the
filename string ahead of it.

## 2. THE USERNAME'S SUPPLY — the identity chain's maintainer link

Act 1 is performed at the collaborator's own PyPI account: the username —
the collaborator's own knowledge, carried by no record in this tree — is
the identity the published page's Maintainers block will link
(`pypi.org/user/<username>/`). The chain closes at the published page's
read-back: name → page → repo → author → account.

## 3. THE 2FA — the standing mandate

The account's two-factor authentication stands on — PyPI's mandate for
every account, the collaborator's own hands at the account settings. No
upload without it.

## 4. THE TAG'S PUSH — the trigger

```shell
git tag v0.1.0 && git push origin v0.1.0
```

The tag is minted from `pyproject.toml`'s version field
(`version = "0.1.0"`) — the number typed once, ever; the workflow asserts
the match at machine hands before anything ships. The push fires only
after the metadata and flip units are green (the release unit's own
sequence).

## 5. THE APPROVAL CLICK — the environment's required reviewer

At the run (the repo's Actions tab), the `pypi` environment's required
reviewer approves the deployment — the second human hand at the public
act; the run holds at the gate until then.

## 6. THE GITHUB RELEASE — the record's own story

Cut the release at the tag (Releases → Draft a new release → the `v0.1.0`
tag), the notes carrying the era's summary — the record's own story,
never an empty auto-generated body.

## The free-tier truth — $0 throughout

The hosting, the upload, the bandwidth, the runner: all free — PyPI's
public index, GitHub's free public runner. The 2FA is the account's own
standing, not a cost of this channel. No paid tier anywhere in the lane.

## The immutable law — the first number permanent

Once `0.1.0` is uploaded, the filename is reserved forever at the index.
A mistake is cured only forward — yank + `0.1.1`, never a re-publish
under the same number; the yank is a hiding, never a deletion (a yanked
file still resolves at an exact pin). Everything right BEFORE the first
upload.

## The honest statement

The publish trades the private, unexercised record for the public,
permanent one — the honest statement (the cures, the carries, the opens)
rides the effort's record whole:
[the publish design brief §3](.plans/ideation/2026-11-28-prioritree-publish/reports/synthesize/publish-design.md).
