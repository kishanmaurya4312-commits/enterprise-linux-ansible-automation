<div align="center">

# Enterprise Linux Automation & Configuration Management

[![Ansible](https://img.shields.io/badge/Ansible-Automation_Platform-EE0000?style=for-the-badge&logo=ansible&logoColor=white)](https://www.ansible.com/)
[![RHEL](https://img.shields.io/badge/RHEL_8_%26_9-CIS_Hardened-CC0000?style=for-the-badge&logo=redhat&logoColor=white)](https://www.redhat.com/)
[![Azure VMs](https://img.shields.io/badge/Azure-Dynamic_Inventory-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://azure.microsoft.com/)
[![Python](https://img.shields.io/badge/Python_%26_Bash-Compliance_Audits-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

**Enterprise Linux infrastructure automation platform leveraging Ansible, Ansible Automation Platform (AAP/Tower), Red Hat Satellite, Azure Dynamic Inventory, CIS Benchmark Hardening for RHEL 8/9, LVM storage automation, rolling wave OS patching, drift remediation, and Python/Bash compliance reporting.**

</div>

---

## Linux Automation & Patch Lifecycle Architecture

```mermaid
flowchart LR
    AAP["Ansible Automation Platform (AAP / Tower)"] -->|"azure_rm Dynamic Inventory"| AzureVMs["Azure RHEL 8 & RHEL 9 VMs"]
    AAP -->|"Playbook site.yml"| Baseline["Role: linux_baseline (Users, SSH, Sudo, Systemd)"]
    Baseline --> LVM["Role: storage_lvm (VG, LV, XFS, fstab)"]
    LVM --> CIS["Role: cis_hardening (SSH, Sysctl, Permissions)"]
    Satellite["Red Hat Satellite Content Views"] -->|"25% Rolling Waves"| Patch["Role: satellite_patching (dnf + Reboot + Verify)"]
    AzureVMs --> Audit["Python & Bash Compliance Reporter"]
    Audit --> Dashboard["Patch & CIS Fleet Compliance JSON"]
```

---

## Repository Structure

```text
enterprise-linux-ansible-automation/
├── .gitignore
├── README.md
├── ansible.cfg                            # Pipelining, forks=20, privilege escalation
├── collections/requirements.yml           # azure.azcollection, ansible.posix, redhat.satellite
├── inventory/
│   ├── azure_rm.yml                       # Azure VM dynamic inventory grouped by tags & RHEL version
│   └── group_vars/all.yml                 # Baseline packages, ops users, LVM disk specs
├── roles/
│   ├── linux_baseline/tasks/main.yml      # Users, SSH keys, least-privilege sudo, systemd
│   ├── storage_lvm/tasks/main.yml         # LVM VG/LV provisioning, XFS & persistent fstab
│   ├── cis_hardening/                     # RHEL 8/9 CIS Level 1 SSH, sysctl & permission controls
│   └── satellite_patching/tasks/main.yml  # Satellite subscription, dnf security patch & reboot
├── playbooks/
│   ├── site.yml                           # End-to-end provisioning & CIS hardening
│   └── rolling-patch.yml                  # 25% rolling wave patching with 10% failure guard
├── aap/
│   └── job-templates.yml                  # AAP / Tower Job Templates & monthly schedule
├── scripts/
│   ├── linux_compliance_audit.py          # Fleet CIS & patch compliance JSON report generator
│   └── disk_health_monitor.sh             # Filesystem threshold & systemd service verifier
└── runbooks/
    └── linux-automation-runbook.md        # DNF undo, online LVM resize & drift check commands
```

---

## Quick Start

```bash
# 1. Install Required Ansible Collections
ansible-galaxy collection install -r collections/requirements.yml

# 2. Verify Azure Dynamic Inventory Discovery
ansible-inventory -i inventory/azure_rm.yml --graph

# 3. Run Provisioning & CIS Hardening (Dry-Run Check First)
ansible-playbook playbooks/site.yml --check --diff

# 4. Execute Rolling Patch Wave via Red Hat Satellite
ansible-playbook playbooks/rolling-patch.yml

# 5. Generate Fleet Compliance Report
python3 scripts/linux_compliance_audit.py
```

---

## Author

**Kishan Maurya** — Senior DevSecOps & Azure Platform Engineer  
[LinkedIn](https://www.linkedin.com/in/kishan-devops) • [Email](mailto:Kishan.maurya4312@gmail.com)
