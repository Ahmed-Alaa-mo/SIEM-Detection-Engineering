# Log normalization and field mapping

## Why

Windows and Linux events use different field names. Wazuh decoders extract fields so the same dashboard panels and rules can work across both operating systems.

## Pipeline

`agent -> manager -> pre-decoding -> decoding -> rules -> alert in wazuh-alerts-*`

## Example 1: Windows failed logon (4625)
 ![Win Failled](../../screenshots/win-json.png)
 
## Example 2: Linux SSH failure

![Linux SSH](../../screenshots/linux-jsonV2.png)

## Field mapping table

| Normalized field | Meaning | Windows 4625 field | Linux SSH field | Example value (Windows / Linux) | Used for |
|---|---|---|---|---|---|
| timestamp | when the event happened | @timestamp (event time: data.win.system.systemTime) | @timestamp | 2026-12-06T03:34:35Z / (from alert) | MTTD, alert volume |
| host | where it happened | agent.name | agent.name | win-workstation / linux-azure-01 | Top targets |
| event id / rule | what happened | data.win.system.eventID, rule.id | rule.id | 4625, 100100 / 5710 | Rule matching |
| src_ip | source address | data.win.eventdata.ipAddress | data.srcip | 127.0.0.1 / 203.0.113.5 | Top attackers |
| user | account involved | data.win.eventdata.targetUserName | data.srcuser | win / fakeuser | Account triage |
| action/result | outcome | rule.description, data.win.eventdata.status | rule.description | Windows failed logon attempt / sshd: Attempt to login using a non-existent user | Triage |
| severity | priority | rule.level | rule.level | 5 / 5 | Priority |


![Wazuh Mapping](../../screenshots/linux-jsonV2.png)
 
