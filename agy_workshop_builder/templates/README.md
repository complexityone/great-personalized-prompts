# Google Antigravity Masterclass — Companion Starter Kit (`templates/`)

Every file in this directory is **100% public-safe** and follows the official Google Antigravity (`https://antigravity.google/docs`) customization specifications. You can copy any file directly into your project's `.agents/` directory (workspace-scoped) or `~/.gemini/config/` (machine-wide).

> **Note:** **Easy** track requires **only `BRD.md`** (zero Starter Kit files, zero Git). **Medium** and **Hard** require **zero Git**. **Git** is required **only in Pro** (and at the Pro Git-Worktree milestone of **All Levels**).

## Where Each Template Goes

| Track | Template Path | Copy Destination (`antigravity-workshop/`) | Purpose |
| :--- | :--- | :--- | :--- |
| **All Tracks** | `brd/default_dashboard_brd.md` | `BRD.md` | Unified Business Requirements Document tailored by Industry & Region |
| **Medium+** | `rules/AGENTS.md` | `AGENTS.md` | Lean (<30 lines) startup engineering rules & security invariants |
| **Medium+** | `skills/portal-qa/` | `.agents/skills/portal-qa/` | Progressive-disclosure QA skill (`SKILL.md`, `scripts/verify_portal.sh`, `references/`) |
| **Medium+** | `hooks/hooks.json` + `hooks/scripts/safety_gate.sh` | `.agents/hooks.json` & `.agents/scripts/safety_gate.sh` | Fail-closed `PreToolUse` command & policy guards + `PostToolUse` syntax check |
| **Medium+** | `mcp/mcp_config.json` | `.agents/mcp_config.json` | Headless Chrome DevTools (`chrome_headless`), local SQLite, & HTTP MCP connectors |
| **Hard+** | `agents/architect.md` & `agents/security-critic.md` | `.agents/agents/` | Scoped read-only Markdown specialist roles with `tools: [read_file]` & `commandExecutionPolicy: off` |
| **Hard+** | `ssh/ssh_config.example` | `~/.ssh/config` (or `%USERPROFILE%\.ssh\config`) | OpenSSH remote Linux / Cloud VM connection with `LocalForward` tunnels |
| **Pro** | `workflows/parallel-audit/` | `.agents/workflows/parallel-audit/` | Saved Python Dynamic Workflow (`workflow.json` + `workflow.py`) |
| **Pro** | `plugins/portal-starter-plugin/` | `~/.gemini/config/plugins/portal-starter-plugin/` | Portable 1-click installable team plugin bundle (`plugin.json` + `${PLUGIN_ROOT}`) |
| **Pro** | `sidecars/daily-digest/` | `.agents/sidecars/daily-digest/` | Recurring scheduled sidecar (`builtin: "schedule"`) + UI Sidecar (`has_web_ui: true`) |
| **Pro** | `ci/headless-eval.yml` | `.github/workflows/headless-eval.yml` | Headless `agy -p --output-format json` PR security gate & nightly eval sweep |
