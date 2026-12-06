# Log onboarding

## Overview

The current Wazuh evidence shows two active agents and one disconnected agent in the dashboard. The intended project setup is `win-workstation` (Windows 10) and `linux-azure-01` (Ubuntu 24.04 on Azure).

## Agents

Wazuh server command:

```text
sudo /var/ossec/bin/agent_control -l

Wazuh agent_control. List of available agents:
   ID: 000, Name: localhost (server), IP: 127.0.0.1, Active/Local
   ID: 001, Name: win-workstation, IP: any, Active
   ID: 002, Name: linux-server-01, IP: any, Disconnected
   ID: 003, Name: linux-azure-01, IP: any, Active

List of agentless devices:
```

Dashboard evidence:
- `win-workstation` (ID `001`): Active
- `linux-server-01` (ID `002`): Disconnected
- `linux-azure-01` (ID `003`): Active

![Wazuh endpoints status](../../screenshots/p2_01_agents_active.png)

**Current status:** The dashboard still shows the old/duplicate `linux-server-01` agent as disconnected. The playbook asks to remove agent `002` so that only the two intended agents remain. This removal is **in progress** and must not be reported as completed until verified.

## Windows agent

- Host: `win-workstation`
- Operating system shown in the dashboard: Microsoft Windows 10 Pro
- Agent status: Active
- Installation method, Windows service status, and configuration excerpts: **TODO — collect the PowerShell outputs listed in the playbook.**

Required evidence:
- `Get-Service WazuhSvc`
- `Get-Service Sysmon64`
- `Select-String -Path "C:/Program Files (x86)/ossec-agent/ossec.conf" -Pattern "Sysmon|Haker" -Context 3,3`

## Linux agent on Azure

The dashboard identifies `linux-azure-01` as Ubuntu 24.04 LTS and shows it as Active.

The following command was run on `linux-server-01`:

```text
sudo systemctl is-active wazuh-agent
active
```

**Important:** This output confirms that the local `wazuh-agent` service is active on the machine where the command was run. It does not, by itself, prove that this machine is the intended Azure agent or that the Wazuh manager currently sees it as connected. The manager-side evidence currently shows agent `002` disconnected and agent `003` active.

![Linux agent service status](../../screenshots/p2_02_linux_agent_service.png)

## File Integrity Monitoring on Haker

**Status: In progress.** The create/modify/delete test and the corresponding three `syscheck` alerts have not yet been provided.

Required evidence:
- Create, modify, and delete `fim_test.txt` in the monitored `Haker` folder.
- In Discover, select `wazuh-alerts-*` and filter:
  `agent.name: win-workstation and rule.groups: syscheck`

![FIM Haker alerts](../../screenshots/p2_03_fim_haker_alerts.png)

## Sysmon

**Status: Not verified yet.** The Windows agent is Active, but no Discover result has been provided for:

```text
data.win.system.providerName: Microsoft-Windows-Sysmon
```

If the query returns no events, report: "Sysmon installed, forwarding not verified."

## Tailscale

**Status: Evidence pending.** Capture the Tailscale Machines page and hide the account email before saving.

![Tailscale machines](../../screenshots/p2_04_tailscale_machines.png)

## Known limitations and pending evidence

- Remove agent `002` only after confirming it is the obsolete duplicate; then refresh the dashboard and capture the final two-agent view.
- Windows service and configuration outputs are not yet available.
- FIM events and Sysmon forwarding are not yet verified.
- Tailscale screenshot is pending.
