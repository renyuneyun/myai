---
name: env-isolation
description: Use when installing or running external tools, interpreters, package managers, CLIs, or libraries in a workspace — especially when a tool would otherwise install globally, write to the system or `~/.local`, or share an environment with another workspace.
---

# Environment Isolation

## Overview

**Core principle:** never install globally. Each workspace gets its own environment, at the path its own tooling expects, so projects don't collide and the host stays clean. Create an environment on demand; don't lean on the system's.

## When to Use

- Installing or running any external tool: Python/Ruby/Node/Bun/Rust/Go CLIs, libraries, package managers, compilers.
- **Symptom you are about to violate this:** you are about to run `pip install`, `npm install -g`, `apt`, or `sudo` against the system — or a toolchain is about to land in `~/.local` or `/usr/local`.

Not for: tools already on `PATH` that need no install.

## Layout

The environment lives at its runtime's **conventional workspace-local path** — `.venv`, `node_modules/`, `vendor/bundle` — so the tool finds it without configuration. `.envs/` holds what a tool insists on storing elsewhere and the harness doesn't already provide: caches, registries, downloaded toolchains. A shared cache the harness deliberately provides (a mount, say) is external infrastructure, not workspace state. Add `.envs/` and each environment directory (`.venv/`, `node_modules/`, `vendor/bundle/`) to the workspace `.gitignore`.

| Runtime | Environment (workspace-local) | Cache / state → `.envs/` |
|---------|-------------------------------|--------------------------|
| Python | `.venv` (uv) | `UV_CACHE_DIR`, `UV_PYTHON_INSTALL_DIR` |
| Node / npm | `node_modules/` | `npm_config_cache` |
| Bun | `node_modules/` | `BUN_INSTALL` |
| Rust | rustup toolchain · `target/` | `CARGO_HOME`, `RUSTUP_HOME` |
| Go | — | `GOMODCACHE`, `GOCACHE` |
| Ruby | `vendor/bundle` | — |
| Conda | `.envs/conda` (no conventional path) | — |

## Modified tools

Patching a third-party tool to make it work produces a fork, not a scratch file. If the tool
is maintained in a repo you own, fix it there. Otherwise keep the modified copy at
`.envs/bin/<tool>`, and record the upstream version and the reason for the patch where the
project will find them. A patched copy that exists only in a temp directory is gone before
anyone can review it, and the same failure gets rediscovered on the next run.

## Python (uv)

`uv` manages Python environments; don't create one by hand.

- **Project with `pyproject.toml`** — `uv sync` creates `.venv` at the project root; `uv add PKG` adds a dependency; `uv run CMD` runs inside it. No activation.
- **Standalone workspace** — `uv venv` creates `.venv`; then `uv pip install --python .venv/bin/python PKG`, and run `.venv/bin/PKG`.
- **Interpreters** — prefer one already installed: `--no-managed-python` on `uv run` / `uv sync`, and `UV_PYTHON_DOWNLOADS=never` to forbid fetching one. If a download is needed, keep it local: `UV_PYTHON_INSTALL_DIR=.envs/uv/python`.
- **Caches** — disposable download state, not part of the environment. Set `UV_CACHE_DIR=.envs/uv/cache` when no cache is provided for you; a shared cache the harness deliberately mounts is fine, and `uvx` reuses whatever cache is active. Read the real default from `uv cache dir` instead of assuming a path.
- **Reused CLI tools** — `uv tool install` with `UV_TOOL_DIR=.envs/uv/tools` and `UV_TOOL_BIN_DIR=.envs/uv/bin`; don't rely on `uvx` for anything you'll run again.
- **Existing env wins** — if the project already has a `.venv` (or a checked-in `venv/`), use it as-is; don't migrate it unasked.

Set variables per command, since shell state doesn't persist: `UV_CACHE_DIR=.envs/uv/cache uv sync`.

## Rules

1. **On demand.** Create an environment lazily, only when a tool is actually needed — never preemptively.
2. **Workspace-local.** Installed toolchains and environments never land in the system, `~/.local`, or `/usr/local`; a worktree is its own workspace and gets its own `.venv`. Download caches go in `.envs/` unless a deliberately provided shared cache exists.
3. **Explicit invocation.** Call tools by path (`.venv/bin/tool`, `node_modules/.bin/tool`); don't rely on shell activation that won't persist between commands.
4. **Prefer curated defaults.** Python → `uv`. Install the minimum needed.
5. **Self-contained and reproducible.** Keep `.envs/` out of git; record the setup command where the project will find it (README or notes) so the environment can be rebuilt.
6. **Never `sudo`** for project tooling.

## Red Flags — stop and comply

- `pip install X` against a system (often externally-managed) Python → use a workspace `.venv` via `uv`.
- `python -m venv`, `virtualenv`, or `conda create` in a uv workspace → `uv sync` or `uv venv`.
- `poetry` or `pipx` for new work → `uv`, unless the project already uses them.
- `npm install -g` → install into the project `node_modules/`; `npx` is fine when it uses the harness's shared cache, otherwise set `npm_config_cache`.
- Installed state outside the workspace: `~/.local/bin`, `~/.local/share/uv/{python,tools}`, or system site-packages.
- A locally patched copy of an installed tool kept outside the workspace, or a patch that only
  exists in a temp directory.
- Two environments in one workspace (a `.venv` next to `.envs/venv`) — keep the conventional one.
- Two different workspaces sharing one environment — environments are per-workspace.
