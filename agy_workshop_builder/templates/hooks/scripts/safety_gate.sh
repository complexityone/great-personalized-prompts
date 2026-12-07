#!/usr/bin/env bash
# Fail-closed PreToolUse command hook: blocks obviously destructive shell commands.
set -euo pipefail

PAYLOAD="$(cat)"

if echo "$PAYLOAD" | grep -qE 'rm[[:space:]]+-rf[[:space:]]+(/|~|\.\.)|git[[:space:]]+push[[:space:]]+--force|mkfs\.|dd[[:space:]]+if='; then
  printf '{"decision":"deny","reason":"Blocked by safety_gate.sh: destructive command detected."}\n'
  exit 0
fi

printf '{"decision":"allow","reason":"Passed safety_gate.sh"}\n'
