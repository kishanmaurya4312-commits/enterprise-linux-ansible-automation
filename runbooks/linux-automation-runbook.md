# Enterprise Linux Automation & Patching Runbook

## 1. Rolling Patch Failure Recovery
- `playbooks/rolling-patch.yml` enforces `serial: "25%"` and `max_fail_percentage: 10`.
- If a wave halts:
  1. Check `/var/log/dnf.log` and `subscription-manager status` on the failed host.
  2. Roll back the last DNF transaction if an OS package breaks an app dependency:
     ```bash
     dnf history list
     dnf history undo <transaction-id> -y
     ```

## 2. Online LVM Storage Expansion (Zero Downtime)
```bash
# After expanding the Azure Managed Disk in Portal/Terraform:
pvresize /dev/sdc
lvextend -r -L +20G /dev/vg_app_data/lv_app_logs
df -h /var/log/enterprise
```

## 3. Configuration Drift Detection (`--check --diff`)
```bash
ansible-playbook playbooks/site.yml --check --diff
```
