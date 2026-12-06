# Phishing Response SOAR Playbook

> **Status: Design only; not executed in the lab.** Keep this statement unless the team actually implements and tests the playbook.

## Trigger
TODO: Define the trigger, such as a user-reported suspicious email or a mail-gateway alert.

## Response workflow

| Step | Action | Automated or analyst | Tool | Decision / output |
|---|---|---|---|---|
| 1. Trigger | Receive and register the report/alert | TODO | Mail gateway / ticketing | TODO |
| 2. Enrich | Extract sender, URLs, domains, hashes, and message metadata | TODO | VirusTotal, URLhaus, other approved sources | TODO |
| 3. Decide | Assess whether the message is malicious, benign, or needs more review | Analyst | TODO | Malicious / benign / uncertain |
| 4. Containment | Quarantine email, block indicators, or isolate affected account/device if justified | TODO | TODO | TODO |
| 5. Scope | Search for other recipients, clicks, downloads, or related alerts | TODO | SIEM / mail platform | TODO |
| 6. Remediation | Remove messages, reset credentials, clean endpoints, or apply other approved actions | TODO | TODO | TODO |
| 7. Close | Record evidence, impact, actions, and lessons learned | Analyst | Ticketing / case record | Closed / escalated |

## Escalation and communication
- Who is notified: TODO
- When escalation occurs: TODO
- Communication channel: TODO
- Approval required for containment: TODO

## Workflow diagram
TODO: Create/export the diagram to `screenshots/p1_02_soar_playbook.png`.

![Phishing SOAR playbook](../../screenshots/p1_02_soar_playbook.png)

## Status
This playbook is a design and was not executed in the lab.
