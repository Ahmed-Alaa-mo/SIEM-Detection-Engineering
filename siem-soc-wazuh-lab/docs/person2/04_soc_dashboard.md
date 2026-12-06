# SOC dashboard

Index pattern: `wazuh-alerts-*`

| Panel | Type | Field | Description |
|---|---|---|---|
| Alert volume | Line | `@timestamp` (Date Histogram) | `Number of alerts over time (30-minute intervals). Used to detect spikes and abnormal activity, and to plan analyst workload.` |
| Top attackers | Horizontal bar | `data.srcip` | `Alert count per Wazuh rule level (0-15). Helps analysts prioritize: investigate level 10+ first and treat low levels as background noise.` |
| Top targets | Horizontal bar | `agent.name` | `Top 10 source IPs (data.srcip) ranked by alert count. Identifies the most active attackers for blocking and for threat intelligence enrichment. Internal IPs (router, Tailscale) are not real attackers` |
| Severity | Pie | `rule.level` | `Top 10 monitored agents (agent.name) ranked by alert count. Shows which assets are attacked most so protection can be prioritized.` |

 


## What it shows

TODO — write 2–3 sentences after the four panels and the full dashboard have been created and checked.

![Alert volume](../../screenshots/Alert-Volume.png)

![Top attackers](../../screenshots/Top-Attackers.png)

![Top targets](../../screenshots/Top-Targets.png)

![Severity](../../screenshots/Severity.png)

![SOC Operations Dashboard](../../screenshots/dashbord.png)

## Not in the dashboard

MTTD, MTTR, and closure rate come from the triage sheet (`03_soc_kpi_definitions.md`), not directly from these dashboard panels.
