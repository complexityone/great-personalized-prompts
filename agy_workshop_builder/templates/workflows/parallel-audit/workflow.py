"""Dynamic Workflow: 4-way parallel portal audit with structured JSON output."""

target_dir = args.get("target_dir", ".")

AUDIT_SCHEMA = {
    "type": "object",
    "properties": {
        "track": {"type": "string"},
        "status": {"type": "string", "enum": ["PASS", "WARN", "FAIL"]},
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "severity": {"type": "string", "enum": ["Blocker", "High", "Medium"]},
                    "location": {"type": "string"},
                    "issue": {"type": "string"},
                    "fix": {"type": "string"},
                },
                "required": ["severity", "location", "issue", "fix"],
            },
        },
    },
    "required": ["track", "status", "findings"],
}

TRACKS = [
    ("Security & CSP", "Check XSS sinks (innerHTML), Object.hasOwn safety, server.mjs file allowlist, and CSP/nosniff/Referrer-Policy headers."),
    ("WCAG 2.1 AA & Layout", "Check contrast ratios, dark-mode <select>/<option> readability, sticky headers, drawer aria-modal/Escape focus, and 390px overflow."),
    ("Data Schema & Polling", "Validate JSON schema consistency, filter/KPI calculations, fetch response.ok handling, and graceful error/empty states."),
    ("Test & Demo Readiness", "Verify README launch commands, automated unit/smoke test coverage, and zero real PII in sample datasets."),
]


async def run_track(item):
    track_name, checklist = item
    return await agent(
        prompt=(
            f"Audit the web portal in '{target_dir}' strictly for: {track_name}.\n"
            f"Checklist: {checklist}\n"
            "Do not edit files; return concrete findings with exact file:line locations."
        ),
        role=f"Audit {track_name}",
        schema=AUDIT_SCHEMA,
    )


async def main():
    with phase("Parallel Audit"):
        log(f"Launching {len(TRACKS)} parallel audit agents on '{target_dir}'")
        reports = await parallel(TRACKS, run_track)

    with phase("Aggregate Summary"):
        blockers = sum(
            1
            for r in reports
            for f in r.get("findings", [])
            if f.get("severity") == "Blocker"
        )
        log(f"Audit complete: {len(reports)} tracks finished, {blockers} blocker(s) found.")
        return {"target_dir": target_dir, "blockers": blockers, "reports": reports}
