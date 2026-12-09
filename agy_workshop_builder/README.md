# AGY Workshop Builder (`agy_workshop_builder/`)

*[← Back to Great Personalized Prompt Hub](../README.md) · Open [`agy_workshop_builder.html`](./agy_workshop_builder.html)*

*"If you want to use AGY Workshop Builder as a product."*

A standalone, zero-dependency, single-file HTML **Gemini & Google Antigravity (AGY)** workshop studio paired with reusable `.agents/` workspace starter templates (`templates/`). Built across **three clean views** — **Planner** (default landing), **Workshop**, and **Cheat Book**.

## Contents

| Path | Description |
| :--- | :--- |
| [`agy_workshop_builder.html`](./agy_workshop_builder.html) | Self-contained 3-view AGY Workshop Builder app (zero external dependencies, works offline or on GitHub Pages) |
| [`templates/`](./templates/) | Public-safe `.agents/` companion starter kit (`AGENTS.md`, skills, hooks, MCP, workflows, plugins, sidecars, CI) — see [`templates/README.md`](./templates/README.md) |
| [`README.md`](./README.md) | Documentation for this folder |

## Three Clean Views

1. **Workshop (`?view=workshop` / `?view=steps`):**
   - Run either a **Custom Curated Workshop** (launched via `Go to Workshop →`) or any built-in track (`Easy` · `Medium` · `Hard` · `Pro` · `All`).
   - Outcome-first numbered steps with 1-line goals, hoverable slash-command tooltips, 1-click **Copy Prompt** buttons, auto-folding completed steps, and an interactive **Live Finale** (`★`) + **"What You Just Unlocked"** recap.
2. **Cheat Book (`?view=cheatbook`):**
   - **32 concise teaching cards** across **8 topics** (`Start`, `UI`, `Debug`, `Parallel`, `Prompts`, `Rules`, `Automate`, `Safety & Rescue`).
   - Multi-keyword search supporting space/comma `AND` and `|` / `OR` with live `<mark>` highlighting, clickable `/command` pills, bookmarks (`★`), starter snippets, deep links (`?view=cheatbook&q=dark+select`), and an **All 34 Commands** quick table.
3. **Planner (`?view=planner` / `Ctrl+Shift+H` / `Cmd+Shift+H`):**
   - **Step 1 — Context, Platform & 42 Skills:** Starter presets (`45m Exec` · `2h Hands-On` · `6h Full-Day` · `Multi-Day`), target platforms, pain points, collapsible environment constraints drawer (Cloud, Security, OS, Repo, CI/CD, Planner Passcode), sticky Planner pill explanation overlay, and **42 platform-aware skills** with inline `Auto-match` and `Clear`.
   - **Step 2 — Curate with Gemini / AGY:** Copy a Deep Analysis or Quick curation prompt to run in **Gemini** or **AGY**, then paste/upload the single-sequence JSON reply (`schemaVersion: "2.0"`).
   - **Step 3 — Launch, Export & Share:** Toggle **Execution Prompts | Host Talk Track**, open **Live Prompter**, export exact **webpage-format PDF** (Workshop Guide or Host Runbook; HTML downloads disabled), or generate **per-day expiring Attendee QR codes** (built-in offline ISO/IEC 18004 QR generator with **Projector Mode**, PNG, and SVG export).

## Standard Built-In Tracks

| Track | Environment | Steps + Finale | Unique Commands | Prompt Style |
| :--- | :--- | :--- | :---: | :--- |
| **Easy** | Web prototype (`prototype.html` + `localStorage`) | `1 → 6` + `★` | **11** | Plain English + 3-field Live Finale |
| **Medium** | Local PC + Node.js JSON Backend | `1 → 8` + `★` | **16** | Structured Full-Stack + 4-field Live Finale |
| **Hard** | Remote Cloud VM + Managed NoSQL Database | `1 → 10` + `★` | **20** | Production Cloud & Multi-Agent + 5-field Live Finale |
| **Pro** | Production Factory (Local PC or Remote VM) | `1 → 15` + `★` | **26** | 6-Block XML + XML Live Finale |
| **All** | Complete Path (Pro + polish) | `1 → 16` + `★` | **28** | 6-Block XML covering all 28 dev commands + Live Finale |

## Key URL Parameters

| Parameter | Example | Effect |
| :--- | :--- | :--- |
| `w` | `<opaque_token>` | Opaque encoded Planner setup (overrides `localStorage`; supports `#w=`) |
| `m` | `<opaque_host_token>` | Unlocks Planner directly (Planner Links only) |
| `view` | `planner`, `workshop`, `cheatbook` | Routes directly to Planner, Workshop, or Cheat Book (legacy `host` also supported) |
| `locked` | `1` | Enables strict Attendee Locked Mode (hides Planner tab & edit links) |
| `q` | `dark+select` | Pre-fills the Cheat Book multi-keyword search bar |
| `os` | `windows`, `mac`, `linux` | Selects OS shown across commands and paths |
| `activeTab` | `easy`, `medium`, `hard`, `pro`, `all` | Selects active standard track |

> **Legacy links:** Previously shared URLs pointing to the root `../index.html?w=...` or `../index.html?view=...` automatically redirect here with all parameters preserved.

## Access Control & Disclaimer

- **Once-per-machine unlock:** Password-only lowercase **`gcloud`** (no username), persisted in shared browser `localStorage` (`portal_machine_unlock_v1`). Unlocking here or on [`../index.html`](../index.html) unlocks all apps permanently until `localStorage` is cleared or **Tools → Lock / Sign Out** is clicked. Active same-day Attendee QR links (`?w=...`) open directly without a password.
- **Disclaimer:** Unofficial educational workshop guide provided AS IS — not an official Google or Google Cloud product, documentation, endorsement, or SLA.
