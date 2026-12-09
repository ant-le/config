# Shared agent guidance

`AGENTS.md`, `skills/`, and `mcp.json` are the portable source. Keep complete skill
directories together so relative references, scripts, profiles and assets remain
available. Select useful skills; installation never authorizes their side effects.

## Shared source and local integration

The shared instructions apply across coding harnesses. Repository instructions
and explicit user requests determine project-specific behavior. Harness tools,
configuration schemas, launch options, provider registrations, account state,
absolute paths and host operating records belong in local configuration or the
host's operating repository. This repository ships no harness adapters, model
launch commands or background configuration service.

Use the installed harness's documented native instruction and skill discovery
locations. Keep a local mapping to the selected source revision; file presence
alone does not establish discovery. Preserve plugins, other skills, credentials,
trust records and user settings. Before updating older linked configuration,
preserve its contents in the native machine-local destination.

[local-onboarding](skills/local-onboarding/SKILL.md) covers existing installations,
new machines, dependencies, safe updates and acceptance. Keep setup inventory and
recovery backups outside Git. Reload idle sessions only when required by the
installed harness; don't interrupt active work.

## Skills

- [local-onboarding](skills/local-onboarding/SKILL.md): inspect and configure a
  local development environment, then verify instruction, skill and project setup.
- [git-workflow](skills/git-workflow/SKILL.md): task branches, existing PRs,
  useful descriptions, and opt-in enforcement.
- [development-retrospective](skills/development-retrospective/SKILL.md): diagnose
  development friction from conversations, changes and checks.
- [model-council](skills/model-council/SKILL.md): coordinate the explicitly
  requested model panel through available native delegation capabilities.
- [improve](skills/improve/SKILL.md): requested bounded iterative improvement with
  `model-council`; it is not the default for ordinary edits.
- [obsidian-markdown](skills/obsidian-markdown/SKILL.md): vault Markdown and Bases
  while preserving existing formats.

The council profile records model identities, requested reasoning levels and
review weights as portable preferences. Resolve them through the current harness's
documented capabilities; never silently replace unavailable models, settings or
seats. Existing model choices and weights are preserved.

## MCP definitions

[mcp.json](mcp.json) supplies credential-free service URLs. Native registration and
OAuth/API-key authentication stay local to each harness and host. Preserve working
host-specific routes and private headers; don't automatically replace them with
these templates. Registration does not prove a successful lookup. Real calls need
authorization for their data and cost scope.

## Git conventions and enforcement

Shared instructions provide defaults for branch names, task branches and PR
content. Existing project conventions take precedence. Each repository opts into
mechanical enforcement through its own native rules and CI; installing this
configuration never changes repository settings. See
[enforcement](skills/git-workflow/references/enforcement.md).

## Validation

Run `mise run check:config` for publishable JSON/TOML. `mise run check` also uses installed Neovim/tmux and checks whitespace.
Validation, native discovery, authenticated service acceptance and deployment are
separate results.
