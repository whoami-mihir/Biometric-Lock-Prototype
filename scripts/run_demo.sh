#!/usr/bin/env bash
# run_demo.sh <user> <pin>
# Example: ./run_demo.sh alex 1234
set -euo pipefail
if [ "$#" -ne 2 ]; then
  echo "Usage: $0 <demo-user> <pin>"
  exit 2
fi
USER="$1"
PIN="$2"
python3 software/lock_controller.py --demo-user "$USER" --pin "$PIN"
