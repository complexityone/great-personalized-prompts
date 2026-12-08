# Live Interview Studio (`live-interview/`)

*[← Back to Great Personalized Prompt Hub](../README.md) · Open [`live-interview.html`](./live-interview.html)*

*"If you want to use Live Builder as a product."*

A standalone, zero-dependency, single-file HTML structured technical interviewing studio built for **Gemini** and **Google Antigravity (AGY)** — featuring a **2-stage dynamic JD-first prompt builder**, local resume/JD parsing, project-referenced Unverified Claims, human-speed color-phrased spoken question cards, and **2 self-contained same-difficulty follow-ups** on every question.

## Contents

| File | Description |
| :--- | :--- |
| [`live-interview.html`](./live-interview.html) | Self-contained Live Interview Studio app (HTML + CSS + JS, zero external dependencies, works offline or on GitHub Pages) |
| [`README.md`](./README.md) | Documentation for this folder |

## Core Workflow (3-Step Dynamic Interview Builder)

1. **Step 1 — Context & JD-First Discovery:**
   - Paste the **Job Description** (up to 10,000 chars) and optional **Candidate Profile / Resume**.
   - Upload or drag-and-drop **`.pdf`**, **`.docx`**, **`.rtf`**, **`.txt`**, or **`.md`** files locally in the browser (up to 5 MB, zero external servers) with 1-click **PII redaction**.
   - Pick **Difficulty** (`Easy` · `Medium` · `Hard` · `Expert` — matched strictly as selected), **Duration** (`60m` · `90m` · `120m` or custom), and persistent **Discovery Notes** (preserved until manually cleared or confirmed via **New Interview**).
   - Copy the **Stage 1 Discovery Prompt** (`schemaVersion: "discovery-1.0"`).
2. **Step 2 — Granular JD Pill Selection:**
   - Click **Paste Discovery JSON** (or press `Ctrl+V` / `Cmd+V` anywhere on the Planner tab) — or click **Try Sample** to preview immediately.
   - Review **14–22 JD-focused topic pills** (`5–7` auto-selected + `10–16` optional pills, parser supports up to 40 JD pills and 30 claims) with `All` / `Clear` bulk actions, hover reasoning in the sticky navbar, and inline `+ Add custom pill` forms.
   - Review secondary **Resume Claims & JD Gaps to Verify**.
   - Copy the **Stage 2 Final Interview Prompt** (defaults to compact **Same Chat** mode, with a checkbox to include the full JD & Resume for a new chat).
3. **Step 3 — Load & Run Live:**
   - Click **Paste Final JSON & Load** (or `Ctrl+V` / `Cmd+V`, or upload `.json`) to load the curated plan (`schemaVersion: "2.1"`).
   - Automatically clears previous candidate live marks/notes/timer (while keeping JD, uploaded resume, and persistent Discovery Notes) and switches straight to **Q1** in the Live Cockpit.

## Live Interview Cockpit Highlights

- **Minimal single-card deck view:** Sticky category & Q# pill navigator, compact navbar timer (`Click` Start/Pause · `Double-click` Reset), `Next →`, and `✓ Mark Asked & Next →`.
- **Natural color-phrased spoken pauses:** Questions and both follow-ups render in balanced sense-making (`~5–8` word) colored chunks so you never hit choppy 2–3 word fragments, broken adjective-noun pairs, or glued words when selecting/copying text.
- **Clear everyday spoken grammar:** Direct subjective clauses (`Subject + Helping Verb + Main Verb + Object`), repeating the real subject as a subject with full helping verbs & main verbs, simple everyday English paired with exact technical terms, scenario/decision asks (no bare textbook "A vs B" trivia), and interrogative `?` endings.
- **2 follow-ups visible immediately:** Every question displays **Follow-up 1 →** and **Follow-up 2 →** with zero extra clicks.
- **Built-in 25-question starter bank (`python-django-60`):** 5 categories (`Unverified Claims` anchored to concrete sample resume projects, `Python`, `SQL`, `RAG`, `Django`), 5 focused 1-by-1 scenario questions each, and 2 self-contained follow-ups each — ready to customize in **Gemini** or **AGY**.

## Privacy, Access & Exports

- **Once-per-machine unlock:** Password-only lowercase **`gcloud`** (no username), stored in shared browser `localStorage` (`portal_machine_unlock_v1`). Unlocking here or on [`../index.html`](../index.html) keeps all hub apps unlocked permanently until `localStorage` is cleared or **Tools → Lock / Sign Out** is clicked.
- **Strict Zero-PII sharing:** Reusable plan URLs and built-in offline ISO/IEC 18004 QR codes block resumes, JDs, discovery notes, scores, and candidate aliases via `FORBIDDEN_PII_KEYS` + `assertZeroPiiPayload()`.
- **Webpage-format PDF export:** Export **Scorecard**, **Interviewer Guide**, or **Candidate-Safe Prompts** via native print-to-PDF (HTML downloads are disabled).
- **Disclaimer:** Independent structured interviewing aid provided AS IS — not an official ATS or legal advice. Humans own all hiring evaluations.
