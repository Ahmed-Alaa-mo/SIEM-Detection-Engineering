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

There is an example of our Investegation :

![SOC KPI sheet](../../screenshots/Investegation-sheet-01.png)
![SOC KPI sheet](../../screenshots/Investegation-sheet-02.png)
![SOC KPI sheet](../../screenshots/Investegation-sheet-03.png)
