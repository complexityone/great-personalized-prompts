# Business Requirements Document (BRD)
## Project: JAPAC GenAI Customer Opportunities Executive Dashboard

### 1. Executive Summary
Leadership teams need a fast, real-time executive web portal to track active GenAI customer opportunities across five JAPAC sub-regions (**Japan**, **ANZ**, **India**, **ASEAN**, and **Korea / GCR**). The portal must give executives immediate visibility into total pipeline value, active deal count, at-risk exposure, and average deal size while allowing instant slicing by region, pipeline stage, deal health, and **GenAI Tech Stack**.

### 2. Target Users
- **Executive Sponsors & Regional Leads**: Need at-a-glance KPI health and ability to inspect deal blockers in a slide-over detail drawer.
- **Solutions Architects & Engineering Leads**: Need to filter opportunities by `GenAI Tech Stack` (e.g., Gemini API, Vertex AI, RAG / Vector Search, Agentic Workflows, Code Assist) to allocate technical specialists.

### 3. Core Functional Requirements
1. **Executive KPI Strip (`#kpi-grid`)** — 4 reactive KPI cards that recalculate immediately when filters change:
   - Total Pipeline Value (formatted in USD with `tabular-nums`)
   - Active Opportunities Count
   - At-Risk Pipeline Value (`Watch` / `At Risk`)
   - Average Deal Size
2. **Search & Multi-Filter Toolbar**:
   - Instant keyword search (company name, opportunity title, owner, notes)
   - Dropdown filters for **Sub-Region**, **Stage** (`Discovery`, `Architecture`, `PoV`, `Proposal`, `Closing`), **Health** (`On Track`, `Watch`, `At Risk`), and **GenAI Tech Stack**
   - One-click **Reset Filters** control
3. **Sortable Executive Data Table**:
   - Sticky table headers, click-to-sort on Value, Target Close Date, Stage, and Health
   - Clear semantic health badges (`On Track`, `Watch`, `At Risk`)
   - Clickable rows opening an accessible slide-over detail drawer
4. **Accessible Slide-Over Deal Detail Drawer**:
   - Displays deal summary, stakeholders, `GenAI Tech Stack` tags, next milestone, and risk mitigation notes
   - Closes cleanly via Close button, backdrop click, or `Escape` key with proper focus management
5. **Synthetic Data & Live Updates**:
   - 10 realistic **fictional** JAPAC enterprise records balanced across all 5 sub-regions, 5 stages, and 3 health statuses in `data/opportunities.json`
   - Automatic live polling refresh (without losing active filter or scroll state)

### 4. Non-Functional, Security & UX Requirements
- **Theme & Legibility**: Clean dark-mode corporate aesthetic (obsidian/slate surfaces, crisp blue/cyan accents, WCAG 2.1 AA contrast — including readable dark-mode `<select>` dropdown options).
- **Security Hardening**: Zero unsafe `innerHTML` with untrusted data (DOM APIs / `textContent` only), prototype-safe object lookups (`Object.hasOwn`), strict Content Security Policy (CSP), `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, and an allowlisted static file server (`server.mjs`) with path-traversal protection.
- **Responsive Layout**: Zero horizontal overflow at desktop (`1440x900`) and mobile (`390x844`).
- **Privacy**: Strictly fictional synthetic sample records only; zero real customer PII.
