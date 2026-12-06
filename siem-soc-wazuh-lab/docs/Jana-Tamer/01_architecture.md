# SIEM Architecture

## Purpose and scope
This document describes the SIEM architecture for the 500-employee company described in the project README.

**Scope note:** Clearly distinguish the production design from what is implemented in the lab. Do not describe design-only components as deployed.

## Architecture diagram
TODO: Add/export the architecture diagram and save it as `screenshots/p1_01_architecture.png`.

![SIEM architecture](../../screenshots/p1_01_architecture.png)

## Architecture layers

1. **Data sources:** TODO – describe the endpoint, network, identity, cloud, and application sources included in the design.
2. **Collection:** TODO – describe how logs are collected and forwarded (agents, syslog, APIs, or other methods).
3. **SIEM platform:** TODO – describe the Wazuh components and how data is analyzed, indexed, and searched.
4. **SOC outputs:** TODO – describe alerts, dashboards, triage, incident reports, and response actions.

## Lab vs production

| Component | Production design | Lab implementation |
|---|---|---|
| Collection | Agents, syslog, and API connectors | Wazuh agents on Windows and Linux |
| SIEM | Clustered Wazuh deployment | Single all-in-one server |
| Cloud | Cloud audit logs | One Azure VM agent |
| Firewall | Centralized firewall log collection | Design only |
| DNS | Centralized DNS log collection | Design only |
| Identity | Identity-provider / directory logs | Design only |

TODO: Verify this table against the actual lab and project README before submission.

## Evidence
- [ ] `screenshots/p1_01_architecture.png` exists and shows the final diagram.
- [ ] The diagram agrees with the lab-vs-production table.
