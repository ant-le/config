---
name: git-workflow
description: Prepare or continue a task branch, deliver a focused pull request, or define opt-in branch and PR conventions. Use for Git delivery and repository workflow setup; not as an extra test or review gate on every task.
---

# Git workflow

Deliver the authorized change on its owning branch and PR, following the target
repository's conventions and verification policy.

## Branch and scope

Inspect status, remote/default branch, intended comparison base and related open
PRs before editing. Fetch upstream before choosing a new base. Preserve unrelated
changes and unpublished commits. Continue the request's existing branch/PR when
appropriate; don't silently import another PR or create a competing owner.

Follow project naming first. Otherwise use `type/kebab-summary`, with a meaningful
`feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `ci`, `build`, `perf`, or `revert`
prefix. Check native Git ref validity and remote collisions. Create/switch the task
branch before changing tracked project files. Do not commit implementation directly
to the default or release branch. Use separate workspaces for concurrent writers;
read-only work needs no new implementation branch.

## Commit and PR

Run checks appropriate to changed behavior and the repository's required gates.
Review staged and unstaged changes, relevant untracked files and the final diff
against the intended base. Commit only task-owned work. Do not rewrite or discard
another session's work. Recheck upstream and affected open PRs before delivery.

Write an outcome-focused title and use the repository's PR template. A description
should let a reviewer understand the problem and resulting behavior, the actual
validation commands/results, and any material limitation or rollout action. Keep
simple changes short; include a concrete before/after example when useful. Never
claim tests, deployed behavior or independent review that were not observed.
Omit tool attribution, generated-by text, signatures and co-author trailers.

Push to the task branch and create/update the same request's PR when authorized.
Check the remote head matches the intended commit. Report the PR URL/head and
checks, deployment state, remaining work and next owner action. Passing checks do
not authorize merge. Require owner approval of the current head; don't enable
unrequested auto-merge or treat stale approval as approval of new changes.

## Opt-in enforcement

Shared guidance expresses defaults; it cannot force a human or another harness to
follow them. When a project opts in, read [enforcement](references/enforcement.md)
and use its native branch rules and existing CI. Do not install global Git hooks,
change repository settings or add CI enforcement just by loading this skill.
