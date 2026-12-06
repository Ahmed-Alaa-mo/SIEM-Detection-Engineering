# SOC dashboard

**Status: In progress — dashboard panels have not yet been evidenced.**

Index pattern: `wazuh-alerts-*`

| Panel | Type | Field | Screenshot |
|---|---|---|---|
| Alert volume | Line | `@timestamp` (Date Histogram) | `p2_10_alert_volume.png` |
| Top attackers | Horizontal bar | `data.srcip` | `p2_11_top_attackers.png` |
| Top targets | Horizontal bar | `agent.name` | `p2_12_top_targets.png` |
| Severity | Pie | `rule.level` | `p2_13_severity.png` |

Create and save the four visualizations, then add them to a dashboard named **SOC Operations Dashboard**. Set the time range to cover the lab tests.

For Top attackers, the playbook suggests testing from the host PC (not from inside the VM) with a failed logon against the Windows VM:

```text
net use \\192.168.31.129\IPC$ /user:fakeuser wrongpass
```

If the source still appears as `127.0.0.1`, document that as a limitation rather than claiming an external source IP.

## What it shows

TODO — write 2–3 sentences after the four panels and the full dashboard have been created and checked.

![Alert volume](../../screenshots/p2_10_alert_volume.png)

![Top attackers](../../screenshots/p2_11_top_attackers.png)

![Top targets](../../screenshots/p2_12_top_targets.png)

![Severity](../../screenshots/p2_13_severity.png)

![SOC Operations Dashboard](../../screenshots/p2_14_soc_dashboard.png)

## Not in the dashboard

MTTD, MTTR, and closure rate come from the triage sheet (`03_soc_kpi_definitions.md`), not directly from these dashboard panels.
