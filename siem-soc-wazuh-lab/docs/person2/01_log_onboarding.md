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

![Wazuh endpoints status](../../screenshots/Endpoints-wazuh.png)


## Windows agent

- Host: `win-workstation`
- Operating system shown in the dashboard: Microsoft Windows 10 Pro
- Agent status: Active
- Installation method, Windows service status, and configuration excerpts: **TODO — collect the PowerShell outputs listed in the playbook.**

 ![Win Service status](../../screenshots/Win-Service-Statuse.png)

## Linux agent on Azure

The dashboard identifies `linux-azure-01` as Ubuntu 24.04 LTS and shows it as Active.

The following command was run on `linux-server-01`:

```text
sudo systemctl is-active wazuh-agent
active
```


![Linux agent service status](../../screenshots/LinuxServer-statues.png)

## File Integrity Monitoring on Haker

**Status: Done on one Folder in win machine.** 

- Create, modify, and delete files in the monitored `Haker` folder.
- In File Integirty on Wazuh

![FIM Haker alerts](../../screenshots/File-Integrty.png)


## Tailscale
 The tunnel to share machines with the team
![Tailscale machines](../../screenshots/tailscale.png)

 
