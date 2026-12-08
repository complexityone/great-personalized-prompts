# Great Personalized Prompt

A public, zero-dependency hub of **standalone, single-file HTML personalized prompt builders** crafted for **Gemini** and **Google Antigravity (AGY)**. Every app lives in its own self-contained folder with its own `README.md` for effortless browsing on GitHub, tied together by the searchable root homepage (`index.html`).

## Apps & Folders

| # | Folder / File | Product | Summary | Guide |
| :-: | :--- | :--- | :--- | :--- |
| **Hub** | [`index.html`](./index.html) | **Great Personalized Prompt** | Searchable homepage with keyword filters (`AND` / `OR`), live `<mark>` highlighting, Light/Dark theme, and 3D flip product cards | This file |
| **1** | [`live-interview/`](./live-interview/) | **Live Interview Studio** | Gemini & AGY powered JD-first 2-stage dynamic interview builder, local PDF/DOCX resume parser, project-anchored Unverified Claims, color-phrased spoken questions, and 2 same-difficulty follow-ups per question | [`live-interview/README.md`](./live-interview/README.md) |
| **2** | [`agy_workshop_builder/`](./agy_workshop_builder/) | **AGY Workshop Builder** | Hands-on Gemini & Google Antigravity (AGY) coding workshop studio (`Workshop`, 32-card `Cheat Book`, `Host & Designer`), expiring attendee QR links, and `.agents/` starter templates | [`agy_workshop_builder/README.md`](./agy_workshop_builder/README.md) |

> **Backward compatibility:** Old shared workshop URLs pointing to `index.html?w=...` or `index.html?view=...` automatically redirect to `agy_workshop_builder/agy_workshop_builder.html` with all query/hash parameters intact.

## Repository Layout

```text
.
├── index.html                                  # Searchable homepage hub (GitHub Pages entry point)
├── README.md                                   # Repository overview & folder map
├── live-interview/                             # Card 1 · Product 01
│   ├── live-interview.html                     # Standalone Live Interview Studio app
│   └── README.md                               # Live Interview Studio documentation
└── agy_workshop_builder/                       # Card 2 · Product 02
    ├── agy_workshop_builder.html               # Standalone AGY Workshop Builder app
    ├── README.md                               # AGY Workshop Builder documentation
    └── templates/                              # Reusable .agents/ workspace starter kit
        └── README.md                           # Template copy destinations & track map
```

## Quick Start

- **Hosted (GitHub Pages):** Open the published site root (`index.html`), search by keyword (`/` shortcut), and click any product card to launch.
- **Local (Offline):** Clone this repository and open `index.html` (or open any app's `.html` file inside its folder) directly in any modern browser — no install, server, or build step required.

## Access Control (Once-Per-Machine Password)

- **Password only (no username):** Default password is **`gcloud`** (strictly lowercase, case-sensitive — verified via a salted client-side digest with zero plaintext hint shown in the HTML UI).
- **Shared across every folder:** Unlocking `index.html` or any app saves a shared token in browser `localStorage` (`portal_machine_unlock_v1`). Because `localStorage` is shared across paths on the same origin, you will **not** be asked again on that browser/machine across reloads, new tabs, browser restarts, or switching folders — until you manually clear `localStorage` or click **Lock / Sign Out**.
- **Shared session links:** Active same-day shared QR/session links (`?w=...`) open directly into their locked attendee/panelist view without asking for a password.
- *Note:* All apps are 100% static client-side HTML files with no backend, so this gate is a lightweight access convenience rather than server-side DRM. `localStorage` is scoped per browser profile and origin.

## Adding a New App Folder

To add another Personalized Prompt Builder to this repository:

1. Create a dedicated folder with the standalone HTML app and its own `README.md`:
   ```text
   my-new-builder/
   ├── my-new-builder.html
   └── README.md
   ```
2. *(Optional)* Reuse the shared `localStorage` key `portal_machine_unlock_v1` (token `'8f3c91a4d7b2e056'`) so users who already unlocked the homepage enter with zero extra password prompt.
3. Add a back-link (`<a href="../index.html">← All Builders</a>`) in your app's footer.
4. Append one object to `PROMPT_BUILDERS` in [`index.html`](./index.html):
   ```js
   {
     id: 'my-new-builder',
     productLabel: 'Card 3 · Product 03',
     category: 'Architecture',
     accent: 'violet', // 'blue' | 'emerald' | 'violet'
     lead: 'If you want to use My New Builder as a product',
     title: 'My New Prompt Builder',
     href: 'my-new-builder/my-new-builder.html',
     fileLabel: 'my-new-builder/my-new-builder.html',
     status: 'Ready · Standalone HTML',
     icon: 'layers', // 'mic' | 'layers'
     cta: 'Open Builder →',
     description: 'Concise description of what this prompt builder generates.',
     highlights: ['Capability 1', 'Capability 2', 'Capability 3'],
     keywords: ['keyword-1', 'keyword-2', 'prompt builder']
   }
   ```
5. Add one row to the **Apps & Folders** table above.

## Privacy & Disclaimer

- **100% client-side & public-safe:** Notes, uploaded files, resumes, job descriptions, discovery pills, and preferences stay strictly inside your browser's `localStorage`. Nothing is sent to a remote server by these files.
- **Independent tools:** Provided **AS IS** for educational, workshop, and structured interviewing use. Not an official Google, Google Cloud, or ATS product, nor legal or hiring advice.
