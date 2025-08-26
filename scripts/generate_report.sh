#!/usr/bin/env bash
# generate_report.sh
set -euo pipefail
OUT=reports/unlock_audit_report_$(date -I).md
mkdir -p reports
cat > "$OUT" <<EOF
# Unlock Audit Report
Generated: $(date -u +"%Y-%m-%dT%H:%M:%SZ")

## Summary
This sample report shows recorded unlock events (demo). In production this would pull from signed audit logs.

## Events
$(python3 - <<PY
import json, pathlib
logp = pathlib.Path('logs/biolock.log')
if logp.exists():
    import re
    with open(logp) as f:
        for line in f:
            print('- ' + line.strip())
else:
    print('- (no logs present; run a demo to generate events)')
PY
)
EOF
echo "Report written to: $OUT"
