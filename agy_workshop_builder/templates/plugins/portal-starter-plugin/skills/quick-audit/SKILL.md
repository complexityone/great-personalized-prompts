---
name: quick-audit
description: "Runs a fast security, CSP, and WCAG AA accessibility check across HTML/CSS/JS dashboard files."
---

# Quick Portal Audit

1. Inspect JS/TS files for unsafe `innerHTML` / `outerHTML` sinks and unguarded object indexing.
2. Verify `server.mjs` allowlists served files and sets `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: no-referrer`.
3. Verify dark-mode `<select>` contrast, sticky table headers, and `Escape` dismissal on dialogs.
4. Report any blockers with exact file paths and line numbers.
