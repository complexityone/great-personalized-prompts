# Operating Guidelines (AGENTS.md)
# Keep startup rules concise (<30 lines) to preserve context budget.

## Security & DOM Safety
- Never pass dynamic or JSON-sourced strings into `innerHTML`, `outerHTML`, or `document.write`; construct DOM nodes with `document.createElement` and `textContent`.
- Use `Object.hasOwn(map, key)` (or `Map`) for dynamic lookups to prevent prototype-chain collisions.
- Static servers (`server.mjs`) must enforce a strict file allowlist, normalize paths against traversal, and emit `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: no-referrer`.

## UI, Accessibility & Styling
- Maintain WCAG 2.1 AA contrast across light and dark modes, explicitly styling `<select>` and `<option>` backgrounds/text for dark surfaces.
- Use `font-variant-numeric: tabular-nums` on KPI metrics, currencies, and numeric table columns.
- Modals and slide-over drawers must set `role="dialog"`, `aria-modal="true"`, trap/restore keyboard focus, and close on `Escape`.

## Verification Discipline
- Implement a complete logical change before running tests or browser checks rather than testing after every micro-edit.
- Before claiming a UI task complete, verify desktop (1440x900) and mobile (390x844) layouts with zero console errors and zero failed network requests.
- Use only fictional synthetic sample data; never commit credentials, tokens, or real customer PII.
