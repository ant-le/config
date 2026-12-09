# Personal configuration

Configuration for Kitty, Neovim, tmux, and portable coding-agent guidance.
[agents/](agents/README.md) contains shared personal instructions, complete skill
bundles, and credential-free MCP definitions. It does not configure a particular
coding harness or machine.

## Local setup

Use this checkout as `~/.config` for desktop configurations, or keep a separate
checkout when installing only the agent guidance. Preserve existing machine
configuration and uncommitted work. Native harness settings, discovery paths,
account state and installation records belong on each machine outside this repo.

Before updating an existing installation, inspect native symlinks: older revisions
contain harness settings that this revision removes. Preserve linked settings as
machine-local files before their source disappears. Use
[local-onboarding](agents/skills/local-onboarding/SKILL.md) to reconcile an existing
installation or bootstrap a new machine with its existing tools.

Install a Nerd Font and the applications you use. Neovim manages plugins with
lazy.nvim and language servers with Mason. Follow each project's own toolchain
and checks; prefer its existing mise tasks.

## Validation

```sh
mise run check:config
mise run check
```

The first command validates publishable JSON/TOML configuration.
The full check also loads Neovim/tmux with installed local dependencies and checks
whitespace. Neither installs guidance, authenticates services, runs model requests,
or establishes acceptance on another machine.
