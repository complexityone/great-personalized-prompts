# Executive Portal Starter Kit Plugin

## Overview
A one-click Antigravity plugin bundling the core rules, QA skill, and safety hooks from the **Antigravity 0 → 10 Workshop**.

## What It Provides
- **Rules (`rules/AGENTS.md`)**: Enforces XSS-safe DOM APIs, CSP headers, `tabular-nums`, and WCAG 2.1 AA contrast.
- **Skill (`skills/quick-audit/SKILL.md`)**: Invoke via `/quick-audit` to run a fast security + accessibility sweep.
- **Hooks (`hooks.json`)**: Auto-checks JavaScript syntax on `PostToolUse` using `${PLUGIN_ROOT}` expansion.

## Getting Started
1. Copy `portal-starter-plugin/` into `~/.gemini/config/plugins/` (or register in `.agents/plugins/`).
2. Enable **Executive Portal Starter Kit** under **Customizations → Plugins**.
3. Type `/quick-audit` in chat to verify your workspace.
