#!/usr/bin/env python3
"""Enterprise Linux Patch & CIS Compliance Dashboard Generator."""

from dataclasses import dataclass
import json


@dataclass
class HostCompliance:
    hostname: str
    os_version: str
    cis_score_pct: float
    pending_security_errata: int
    disk_max_used_pct: int
    last_patched: str


def generate_compliance_report(hosts: list[HostCompliance]) -> dict:
    compliant_hosts = [h for h in hosts if h.cis_score_pct >= 95.0 and h.pending_security_errata == 0]
    disk_alerts = [h.hostname for h in hosts if h.disk_max_used_pct >= 85]

    return {
        "total_servers": len(hosts),
        "fully_compliant_servers": len(compliant_hosts),
        "fleet_compliance_pct": round((len(compliant_hosts) / len(hosts)) * 100.0, 2) if hosts else 0.0,
        "disk_threshold_alerts": disk_alerts,
        "hosts": [h.__dict__ for h in hosts],
    }


if __name__ == "__main__":
    fleet = [
        HostCompliance("vm-app-rhel9-01", "RHEL 9.4", 98.5, 0, 52, "2026-12-01"),
        HostCompliance("vm-app-rhel9-02", "RHEL 9.4", 98.5, 0, 61, "2026-12-01"),
        HostCompliance("vm-db-rhel8-01", "RHEL 8.10", 96.2, 2, 87, "2026-11-03"),
    ]
    print(json.dumps(generate_compliance_report(fleet), indent=2))
