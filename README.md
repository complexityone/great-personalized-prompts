# Grept Personalized Prompt

A public, zero-dependency collection of **standalone, single-file HTML personalized prompt builders** and interactive AI skills. Open the searchable homepage (`index.html`) to browse by keyword and launch any builder directly in your browser — **100% client-side**, no build step, no backend server, and no external CDN required.

## Product Catalog

| # | Product | File | When to Use |
| :-: | :--- | :--- | :--- |
| **Hub** | **Grept Personalized Prompt** | [`index.html`](./index.html) | Searchable homepage with keyword filters (`AND` / `OR`), live highlighting, Light/Dark theme, and product cards |
| **1** | **Live Interview Studio** | [`live-interview.html`](./live-interview.html) | Use Live Builder as a product — JD-first dynamic interview pill discovery, resume parsing, spoken color-phrased questions, and 2 follow-ups per question |
| **2** | **AGY Workshop Builder** | [`agy_workshop_builder.html`](./agy_workshop_builder.html) | Design and run hands-on AI coding workshops with curated tracks, a 32-card Cheat Book, Host & Designer studio, and expiring attendee QR links |
| — | **Reference Templates** | [`templates/`](./templates/) | Reusable `.agents/` workspace template snippets for hands-on workshops |

> **Backward compatibility:** Previously shared workshop URLs targeting `index.html?w=...` or `index.html?view=...` automatically redirect to `agy_workshop_builder.html` with all query/hash parameters intact.

---

## Quick Start

1. **Hosted (GitHub Pages / Static Hosting):** Open the repository's published URL (`index.html`), search or click a product card, and launch immediately.
2. **Local (Offline):** Clone or download this repository and open `index.html` (or any builder `.html` file directly) in any modern browser.

---

## Access Control (Once-Per-Machine Password)

- **Password-only gate (no username required):** Default password is **`gcloud`** (lowercase, case-sensitive — verified via a salted client-side digest with zero plaintext hint displayed in the UI).
- **Once per machine:** Unlocking **any** page (`index.html`, `live-interview.html`, or `agy_workshop_builder.html`) stores a shared unlock token in browser `localStorage` (`portal_machine_unlock_v1`). You will **not** be asked for the password again on that browser/machine across reloads, new tabs, browser restarts, or switching between builders — until you manually clear `localStorage` or click **Lock / Sign Out**.
- **Shared QR & session links:** Active same-day shared attendee/panelist links (`?w=...`) open directly into their locked session view without requiring a password.
- *Note:* Because every file is 100% static and client-side with no backend server, this gate is a lightweight access convenience rather than server-side cryptographic DRM. `localStorage` is scoped per browser profile and origin (normal vs. incognito profiles maintain separate storage).

---

## Included Products

### 1. Live Interview Studio (`live-interview.html`)

*"If you want to use Live Builder as a product."*

- **3-Step Dynamic Interview Builder (Interview Planner):**
  - **Step 1 — Context & JD-First Discovery:** Paste the Job Description (up to 10,000 chars) and optional Candidate Profile / Resume (supports local zero-dependency `.pdf`, `.docx`, `.rtf`, `.txt`, and `.md` upload + drag-and-drop with 1-click PII redaction). Pick **Difficulty** (`Easy` · `Medium` · `Hard` · `Expert` — matched strictly as selected), **Duration**, and persistent **Discovery Notes**. Copy the Stage 1 Discovery Prompt.
  - **Step 2 — Granular JD Pill Selection:** Paste the Stage 1 JSON (or press `Ctrl+V` / `Cmd+V` anywhere on the Planner tab) to unlock **14–22 JD-focused topic pills** (`5–7` auto-selected + `10–16` optional pills to toggle ON/OFF, `All` / `Clear`, hover reasoning in the navbar, plus inline `+ Add custom pill`) and secondary **Resume Claims & JD Gaps**. Copy the Stage 2 Final Interview Prompt (defaults to compact Same-Chat mode, with an optional checkbox to include full JD & Resume for a new chat).
  - **Step 3 — Load & Run Live:** Paste or upload the Stage 2 JSON (schema `v2.1`) to auto-switch directly to Q1 (automatically clearing previous candidate live marks/notes while keeping persistent Discovery Notes).
- **Minimal, Human-Speed Live Cockpit:**
  - Compact single-card deck view with sticky category & Q# pill navigation, compact navbar timer (`Click` Start/Pause · `Double-click` Reset), `Next →`, and `✓ Mark Asked & Next →`.
  - **Color-phrased transitional chunks:** Each question and both follow-ups render in natural sense-making (~5–8 word) colored blocks with clean clause breaks, repeated subjects and full helping verbs in everyday spoken English paired with exact technical terms, and exact single-space copy/selection.
  - **Built-in 25-question starter bank (`python-django-60`):** 5 categories (`Unverified Claims`, `Python`, `SQL`, `RAG`, `Django`), 5 short 1-by-1 scenario/decision questions each, **2 self-contained follow-ups** on every question, and 1-click **Generalized Fallbacks** on resume-anchored probes.
- **Privacy & Export:**
  - **Strict Zero-PII sharing:** Shared URLs and built-in offline ISO/IEC 18004 QR codes block resumes, JDs, notes, scores, and candidate aliases via `FORBIDDEN_PII_KEYS` + `assertZeroPiiPayload()`.
  - **Webpage-format PDF export** (Scorecard, Interviewer Guide, Candidate-Safe Prompts) with HTML downloads disabled.

### 2. AGY Workshop Builder (`agy_workshop_builder.html`)

*"If you want to use AGY Workshop Builder as a product."*

- **Workshop View (`?view=workshop`):** Run either a custom AI-curated workshop or built-in progressive tracks (`Easy` · `Medium` · `Hard` · `Pro` · `All`) with 1-line outcome goals, hoverable slash-command tooltips, auto-folding completed steps, and an interactive Live Finale recap.
- **Cheat Book (`?view=cheatbook`):** 32 concise teaching cards across 8 topics with multi-keyword `AND` / `OR` (`|`) search, live `<mark>` highlighting, clickable `/command` pills, bookmarks, starter code snippets, and deep links (`?view=cheatbook&q=dark+select`).
- **Host & Designer (`?view=host` or `Ctrl+Shift+H`):** Unified 3-step AI Workshop Curator featuring **42 platform-aware skills**, cloud/security/OS/repo/CI constraint selectors, single-sequence JSON schema `v2.0` import/export, live talk-track **Prompter**, per-day expiring attendee QR codes (with **Projector Mode**, PNG/SVG export), and exact webpage-format PDF export (no HTML downloads).

#### Standard Workshop Tracks

| Track | Environment | Steps + Finale | Unique Commands |
| :--- | :--- | :---: | :---: |
| **Easy** | Web prototype (`prototype.html` + `localStorage`) | `1 → 6` + `★` | **11** |
| **Medium** | Local PC + Node.js JSON Backend | `1 → 8` + `★` | **16** |
| **Hard** | Remote Cloud VM + Managed NoSQL Database | `1 → 10` + `★` | **20** |
| **Pro** | Production Factory (6-Block XML prompts) | `1 → 15` + `★` | **26** |
| **All** | Complete Path (all dev commands + polish) | `1 → 16` + `★` | **28** |

---

## Adding a New Personalized Prompt Builder

This repository is designed to grow effortlessly. To add a new builder product:

1. Drop your standalone HTML file into the repository root (for example, `system-design-builder.html`).
2. *(Optional)* Reuse the shared `localStorage` key `portal_machine_unlock_v1` (token `'8f3c91a4d7b2e056'`) so users who already unlocked `index.html` enter without re-entering the password.
3. Add a back-link (`<a href="index.html">← All Builders</a>`) in your page footer.
4. Append one object to the `PROMPT_BUILDERS` array in [`index.html`](./index.html):

```js
{
  id: 'system-design-builder',
  productLabel: 'Card 3 · Product 03',
  category: 'Architecture',
  accent: 'violet', // 'blue' | 'emerald' | 'violet'
  lead: 'If you want to use System Design Builder as a product',
  title: 'System Design Prompt Builder',
  href: 'system-design-builder.html',
  fileLabel: 'system-design-builder.html',
  status: 'Ready · Standalone HTML',
  icon: 'layers', // 'mic' | 'layers'
  cta: 'Open Builder →',
  description: 'One concise paragraph explaining what this personalized prompt builder generates.',
  highlights: [
    'Key capability 1',
    'Key capability 2',
    'Key capability 3'
  ],
  keywords: ['system-design', 'architecture', 'scaling', 'prompt builder']
}
```

The new card, category filter chip, keyword search matching, `<mark>` highlighting, and product counter update automatically.

---

## Repository Structure

```text
.
├── index.html                   # Grept Personalized Prompt — searchable homepage hub
├── live-interview.html          # Card 1: Live Interview Studio (standalone)
├── agy_workshop_builder.html    # Card 2: AGY Workshop Builder (standalone)
├── templates/                   # Reference .agents/ templates
└── README.md                    # Public repository documentation
```

## Privacy & Disclaimer

- **100% client-side & public-safe:** All notes, uploaded files, resumes, job descriptions, discovery pills, and preferences stay strictly in your browser's local storage. Nothing is uploaded to a remote server by these HTML files.
- **Independent tools:** Provided **AS IS** for educational, workshop, and structured interviewing productivity use. Not an official Google, Google Cloud, or ATS product, nor legal or hiring advice.
