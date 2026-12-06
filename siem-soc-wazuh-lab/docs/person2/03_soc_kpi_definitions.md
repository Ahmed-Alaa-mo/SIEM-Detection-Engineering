# SOC KPI definitions

| KPI | Definition | Formula | Data source | Why it matters |
|---|---|---|---|---|
| MTTD | Mean time from event to detection | `average(detection_time - event_time)` | Triage sheet | Shows how fast the SIEM sees an attack |
| MTTR | Mean time from detection to resolution | `average(resolution_time - detection_time)` | Triage sheet | Shows how fast analysts respond |
| Alert volume | Alerts per hour or day | `count of alerts per time bucket` | `wazuh-alerts-*` | Shows load and noisy rules |
| Closure rate | Share of alerts closed | `closed alerts / total alerts` | Triage sheet | Shows whether alerts are worked to the end |
| Top attackers | Most active source IPs | Top terms on `data.srcip` | `wazuh-alerts-*` | Finds who to block or investigate |
| Top targets | Most alerted hosts | Top terms on `agent.name` | `wazuh-alerts-*` | Finds the assets under most pressure |

## Data note

Wazuh does not compute MTTD, MTTR, or closure rate directly. They come from `SOC_Triage_Log.xlsx`, filled in by Persons 3 and 4 (and by Person 2 for lab tests).

## Status

**Formulas/definitions documented; values pending triage data.**

The playbook says to record `event_time`, `detection_time`, `resolution_time`, and status for each test alert in `SOC_Triage_Log.xlsx`. No completed triage rows or KPI spreadsheet were supplied with the current evidence.

![SOC KPI sheet](../../screenshots/Investegation-sheet-01.png)
