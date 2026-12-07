#!/usr/bin/env python3
"""Scheduled sidecar script: summarizes At-Risk items from a synthetic JSON dataset."""

import argparse
import json
from pathlib import Path


def build_digest(data_path: Path) -> str:
    if not data_path.exists():
        return f"[Daily Digest] Dataset not found at {data_path}"

    records = json.loads(data_path.read_text(encoding="utf-8"))
    at_risk = [r for r in records if str(r.get("health", "")).lower() == "at risk"]
    watch = [r for r in records if str(r.get("health", "")).lower() == "watch"]

    lines = [
        f"=== Executive Risk Digest ({len(records)} total records) ===",
        f"At Risk: {len(at_risk)} | Watch: {len(watch)}",
    ]
    for item in at_risk:
        name = item.get("company") or item.get("name") or "Unnamed Record"
        region = item.get("subRegion") or item.get("region") or "N/A"
        lines.append(f"  - {name} ({region}): {item.get('stage', 'N/A')}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate daily At-Risk digest.")
    parser.add_argument("--data", default="./data/opportunities.json")
    args = parser.parse_args()
    print(build_digest(Path(args.data)))


if __name__ == "__main__":
    main()
