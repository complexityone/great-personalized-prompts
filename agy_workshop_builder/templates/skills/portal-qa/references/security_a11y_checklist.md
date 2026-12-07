# Security & Accessibility QA Checklist

## Security
- [ ] Zero `innerHTML` / `outerHTML` with data from JSON, URL params, or user inputs.
- [ ] Dynamic object lookups use `Object.hasOwn(obj, key)` or `new Map(...)`.
- [ ] `server.mjs` validates requested paths against an explicit allowlist (no directory traversal via `..` or URL-encoded `%2e%2e`).
- [ ] HTTP responses include `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: no-referrer`.
- [ ] `fetch()` checks `response.ok` and renders safe fallback UI on error.

## Visual & WCAG 2.1 AA Accessibility
- [ ] Text contrast >= 4.5:1 (normal) and >= 3:1 (large text & UI controls).
- [ ] Dark-mode `<select>` and `<option>` elements explicitly declare readable background and foreground colors.
- [ ] Sticky table headers retain an opaque background and `z-index` on scroll.
- [ ] Slide-over detail drawer uses `role="dialog"`, `aria-modal="true"`, closes on `Escape`, and returns focus to the triggering row.
- [ ] Zero horizontal overflow at `1440x900` and `390x844`.
