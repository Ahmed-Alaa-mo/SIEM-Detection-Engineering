# Data Source Inventory

Status values must reflect the actual lab. The playbook identifies Windows with Sysmon (forwarding not verified), Linux, and an Azure VM as lab sources. Firewall, DNS, and identity sources are design only.

| Source | Category | Collection method | Key events / data | Priority | Lab status |
|---|---|---|---|---|---|
| Windows 10 endpoint | Endpoint | Wazuh agent | Windows Security events such as 4624, 4625, 4648; Sysmon events | High | Deployed; Sysmon forwarding not verified |
| Linux server (Azure) | Cloud / endpoint | Wazuh agent | `auth.log`, sudo activity, syscheck | High | Deployed |
| Azure VM | Cloud / endpoint | Wazuh agent | TODO: specify verified Azure/Linux telemetry | High | Deployed; verify exact source |
| Firewall | Network | Syslog | Allow/deny events, ports, source/destination | High | Design only |
| DNS | Network | TODO: specify collector | DNS queries and responses | Medium | Design only |
| Identity provider / directory | Identity | TODO: specify connector | Authentication and account events | High | Design only |
| Applications | Application | TODO: specify agent/API/syslog | Application authentication and audit events | Medium | TODO: confirm design scope |

## Notes and verification
- TODO: Confirm the exact Windows host name and whether Sysmon events reach Wazuh.
- TODO: Confirm the exact Linux/Azure VM source and collected log paths.
- TODO: Add any additional sources actually present in the project.
- Do not mark a source as deployed unless you can show evidence.

## Evidence
TODO: Link screenshots or command output proving deployed sources and agent status.
