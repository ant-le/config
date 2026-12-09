# Opt-in branch and PR enforcement

Select the repository and desired policy before making changes. Inspect existing
rules, required checks, templates, bot branches, release branches and open PRs.
Preserve established exceptions and ownership; never apply policy across all
repositories because one project opted in.

## What can be enforced

- **Work through branches:** native protection/rulesets on the default and release
  branches can require PRs and block force pushes/deletion. A local instruction or
  Git hook cannot enforce this for every client. Review bypass actors explicitly.
- **Branch names:** use native name restrictions when the host and plan support
  them; otherwise validate the PR head name in an existing required CI check.
  Match the agreed convention, allowing legitimate automation and release refs.
  A PR check blocks merge, not branch creation or local commits.
- **PR content:** a template helps authors. A required metadata check can reject
  missing validation, empty required fields or a malformed title. It cannot prove
  the explanation is accurate or that tests really ran; preserve CI and review
  for those claims. Prefer necessary information to mandatory boilerplate.

For a project adopting the shared default, a head-name pattern is
`^(feat|fix|docs|refactor|test|chore|ci|build|perf|revert)/[a-z0-9]+(-[a-z0-9]+)*$`.
Treat this as a starting policy with explicit project exceptions, not a universal
host rule. Don't rename existing work or change release interfaces implicitly.

## CI and trust

Extend existing validation instead of introducing a second framework. Read PR
metadata as data; never interpolate titles, bodies or branch names into executable
shell/code. Use read-only permissions and trusted validator code for untrusted PRs;
metadata checks need no repository secrets, cloud identity or untrusted checkout
execution. Revalidate edits and synchronized/reopened PRs. When merge queues are
used, include the required host event and consistent required-check identity.

On GitHub, a PR-metadata validator should run for `opened`, `edited`,
`synchronize`, `reopened` and `ready_for_review`; its required result must describe
the current PR/head. Gate validation of changed code separately. Do not claim
metadata enforcement is active merely because a workflow or template was added:
the branch rule must require the check from the intended integration. Check actual
host support before promising native name restrictions.

## Acceptance

Validate representative allowed and rejected names, missing and completed PR
content, metadata edits, automation exceptions and stale-head behavior. Confirm
that required checks block merge and unauthorized direct pushes are rejected.
Do not perform destructive pushes against the real default branch to test policy;
use native rule inspection and a disposable branch/repository where authorized.
Report any enforcement boundary that could not be exercised.

First-party references:
[GitHub rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets),
[GitHub Actions events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request).
