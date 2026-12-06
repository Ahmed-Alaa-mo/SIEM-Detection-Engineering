# Log normalization and field mapping

## Why

Windows and Linux events use different field names. Wazuh decoders extract fields so the same dashboard panels and rules can work across both operating systems.

## Pipeline

`agent -> manager -> pre-decoding -> decoding -> rules -> alert in wazuh-alerts-*`

## Example 1: Windows failed logon (4625)

**Status: In progress — real event evidence is required.**

Generate failed logon events on the Windows VM as described in the playbook, then search Discover (`wazuh-alerts-*`) with:

```text
agent.name: win-workstation and data.win.system.eventID: 4625
```

- Raw event (`full_log`): TODO
- Exact JSON field names: TODO
- Ruleset Test pre-decoding / decoding / rule match: TODO
- Screenshot: `p2_07_alert_json_win4625.png`
- Ruleset Test screenshot: `p2_05_logtest_win4625.png` (or use the JSON screenshot if the event does not parse)

## Example 2: Linux SSH failure

**Status: In progress — real event evidence is required.**

Generate failed SSH login attempts on the Azure Linux VM, then search Discover with:

```text
agent.name: linux-azure-01 and rule.groups: authentication_failed
```

Sample log line for Ruleset Test, as supplied by the project playbook:

```text
Dec 3 12:00:00 linux-server-01 sshd[1234]: Failed password for invalid user fakeuser from 203.0.113.5 port 4444 ssh2
```

- Actual alert JSON and exact field names: TODO
- Decoder name and rule ID/description: TODO
- Ruleset Test screenshot: `p2_04_logtest_ssh.png`
- Alert JSON screenshot: `p2_08_alert_json_ssh.png`

## Field mapping table

| Normalized field | Meaning | Windows 4625 field | Linux SSH field | Example value | Used for |
|---|---|---|---|---|---|
| timestamp | When the event happened | `@timestamp` | `@timestamp` | TODO | MTTD, alert volume |
| host | Where it happened | `agent.name` | `agent.name` | TODO | Top targets |
| event id / rule | What happened | `data.win.system.eventID` | `rule.id` | TODO | Rule matching |
| src_ip | Source address | `data.win.eventdata.ipAddress` | `data.srcip` | TODO | Top attackers |
| user | Account involved | `data.win.eventdata.targetUserName` | `data.srcuser` | TODO | Account triage |
| action/result | Outcome | `rule.description` | `rule.description` | TODO | Triage |
| severity | Priority | `rule.level` | `rule.level` | TODO | Priority |

**Validation required:** Confirm every field name in the alert JSON tab and replace any field name above that differs. Fill example values only from real alerts.

## Limitations

- The playbook notes that Windows logons typed locally on the VM may show source IP `127.0.0.1`, not an external attacker.
- No real Windows 4625 or Linux SSH failure alert JSON has been supplied yet, so the field mapping remains a template and is not claimed as verified.
