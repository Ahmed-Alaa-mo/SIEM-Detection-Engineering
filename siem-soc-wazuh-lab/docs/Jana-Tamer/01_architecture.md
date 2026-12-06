# SIEM Architecture

## Purpose and scope
This document describes the SIEM architecture for the 500-employee company described in the project README.

 
## Architecture diagram
 

![SIEM architecture](../../screenshots/architecture.png)

## Architecture layers

1. **Data sources:**  we have a windows 10 pro as a locak machine and linux server in azure cloud hosting.
2. **Collection:**  every endpoint has an agent that is send the log to wazuh server .
 
## Lab vs production

| Component | Production design | Lab implementation |
|---|---|---|
| Collection | Agents, syslog, and API connectors | Wazuh agents on Windows and Linux |
| SIEM | Clustered Wazuh deployment | Single all-in-one server |
| Cloud | Cloud audit logs | One Azure VM agent |
| Firewall | Centralized firewall log collection | Design only |
| DNS | Centralized DNS log collection | Design only |
| Identity | Identity-provider / directory logs | Design only |

 
