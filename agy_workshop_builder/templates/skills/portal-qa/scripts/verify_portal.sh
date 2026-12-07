#!/usr/bin/env bash
# Quick static pre-flight check for web dashboard projects.
set -euo pipefail

TARGET_DIR="${1:-.}"
echo "=== Portal QA Pre-Flight Check: ${TARGET_DIR} ==="

FAIL=0

# 1. Check JS syntax with node --check if node is available
if command -v node >/dev/null 2>&1; then
  for f in "${TARGET_DIR}"/*.js "${TARGET_DIR}"/*.mjs; do
    if [[ -f "$f" ]]; then
      if node --check "$f"; then
        echo "[PASS] Syntax OK: $f"
      else
        echo "[FAIL] Syntax error: $f"
        FAIL=1
      fi
    fi
  done
fi

# 2. Flag risky DOM sinks
if grep -rnE '\.(innerHTML|outerHTML)\s*=|document\.write\(' "${TARGET_DIR}" --include='*.js' --include='*.ts' 2>/dev/null; then
  echo "[WARN] Found potential unsafe DOM HTML injection sink above; prefer textContent / createElement."
else
  echo "[PASS] No innerHTML/outerHTML/document.write sinks detected."
fi

# 3. Check security headers in server.mjs if present
if [[ -f "${TARGET_DIR}/server.mjs" ]]; then
  for hdr in "Content-Security-Policy" "X-Content-Type-Options" "Referrer-Policy"; do
    if grep -q "$hdr" "${TARGET_DIR}/server.mjs"; then
      echo "[PASS] Header present in server.mjs: $hdr"
    else
      echo "[FAIL] Missing security header in server.mjs: $hdr"
      FAIL=1
    fi
  done
fi

exit "$FAIL"
