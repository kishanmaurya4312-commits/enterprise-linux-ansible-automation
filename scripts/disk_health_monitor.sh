#!/usr/bin/env bash
set -euo pipefail

# Automated Linux Filesystem & Service Health Check Script
THRESHOLD="${1:-85}"
echo "=== Filesystem Utilization Check (Threshold: ${THRESHOLD}%) ==="

df -PTh | awk -v thresh="$THRESHOLD" 'NR>1 && $2 !~ /tmpfs|devtmpfs/ {
  gsub(/%/, "", $6);
  if ($6+0 >= thresh) {
    printf "ALERT: %s mounted on %s is at %s%% utilization\n", $1, $7, $6;
    exit_code=1;
  } else {
    printf "OK: %s (%s) -> %s%%\n", $7, $2, $6;
  }
} END { exit exit_code }'

echo "=== Critical Systemd Services Status ==="
for svc in sshd chronyd auditd firewalld; do
  if systemctl is-active --quiet "$svc"; then
    echo "OK: $svc is active"
  else
    echo "CRITICAL: $svc is NOT active"
    exit 1
  fi
done
