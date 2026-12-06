# Triage Report: TODO – actual alert title

> Triage exactly one alert that really appeared in Wazuh. A Rule 100101 alert is suggested by the playbook.

## 1. Alert details
- Rule ID: TODO
- Rule level: TODO
- Alert ID: TODO
- Agent / host: TODO
- Event time (Cairo): TODO
- Detection time (Cairo): TODO
- Source IP: TODO
- User: TODO
- Event ID: TODO

TODO: Add a screenshot of the real alert and link it here.

## 2. Classification
- Classification: TODO (true positive / false positive / benign / needs confirmation)
- Reason: TODO, based on evidence.

## 3. Investigation steps
- Discover query used: TODO
- Related events for the same user and host in the same hour: TODO
- Was there a successful logon after the failures (Event 4624)? TODO
- Was the source local (`127.0.0.1`) or external? TODO
- Other checks performed: TODO

## 4. Enrichment
- Asset context / machine role: TODO
- If the source IP is external, ask Person 5 for threat-intelligence context.
- If the source is local/private, explain the limits of public reputation lookups.

## 5. Verdict and impact
TODO: State the evidence-based verdict and potential impact. Do not overstate what the logs prove.

## 6. Escalation message
- To: TODO (role/team; do not put personal email addresses in the repository)
- Subject: TODO

TODO: Write a short message containing summary, evidence, and requested action.

## 7. Actions and timeline
- Event time (Cairo): TODO
- Detection time (Cairo): TODO
- Resolution time (Cairo): TODO
- Status: TODO

TODO: Add one corresponding row to the team's `SOC_Triage_Log.xlsx` using the required columns: `alert_id`, `event_time`, `detection_time`, `resolution_time`, `status`.
