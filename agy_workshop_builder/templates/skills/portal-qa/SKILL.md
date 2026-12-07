---
name: portal-qa
description: "Audits and verifies web dashboards for XSS/CSP security, dark-mode WCAG AA accessibility, static server hardening, and desktop/mobile browser telemetry. Use when reviewing or QA-testing frontend dashboards."
metadata:
  publisher: "workshop-starter"
  version: "1.0.0"
---

# Executive Portal Security, Accessibility & Browser QA Skill

Follow this structured verification workflow before declaring any web dashboard ready.

## Step 1: Static & Syntax Pre-Check
1. Run `bash scripts/verify_portal.sh <project_dir>` to scan for unsafe `innerHTML` assignments, missing security headers, and JavaScript syntax errors.
2. Review every item in `references/security_a11y_checklist.md`.

## Step 2: Live Server & Browser Telemetry (`/browser`)
1. Start the application server (`node server.mjs`, `npm run dev`, or `ng serve`) on an available `localhost` port.
2. Open the URL in Chrome via `/browser` (or headless Chrome DevTools MCP).
3. Assert **zero** console errors, **zero** uncaught exceptions, and **zero** 4xx/5xx network responses.
4. Inspect desktop (`1440x900`) and mobile (`390x844`) viewports to confirm zero horizontal overflow (`document.documentElement.scrollWidth <= window.innerWidth`).
5. Capture a PNG screenshot of the KPI container (`#kpi-grid`) and test primary interactive controls (key filter dropdown, search, column sort, and slide-over drawer `Escape` close).

## Step 3: Report Format
Summarize findings grouped by **Blocker**, **Warning**, and **Verified Checks**, citing exact file paths and line numbers.
