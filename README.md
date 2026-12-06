# SIEM Detection Engineering, Alert Triage & SOC Operations

DEPI project (track: Incident Response). A Wazuh-based SOC lab: log onboarding, custom detection rules, alert triage, MITRE ATT&CK mapping, threat intelligence enrichment and an AI-assisted triage workflow.

**Start here:** [Lab topology](#lab-topology), then [Project status](#project-status), then the evidence for each member in `docs/`.

## Lab topology

```mermaid
flowchart LR
  subgraph HOST["Host PC: VMware Workstation, NAT 192.168.31.0/24"]
    WZ["wazuh-server<br/>Ubuntu, Wazuh 4.9.2"]
    WIN["win-workstation<br/>Windows 10 + Wazuh agent"]
    KALI["Kali Linux<br/>(prepared, not used yet)"]
  end
  subgraph AZ["Microsoft Azure"]
    LIN["linux-azure-01<br/>Ubuntu 24.04 + Wazuh agent"]
    OLL["vm-ollama-soc<br/>Ollama, qwen2.5:1.5b"]
  end
  TEAM["Team members<br/>(Tailscale Share)"]
  WIN -->|agent :1514| WZ
  LIN -->|agent via Tailscale| WZ
  WZ -->|SSH tunnel :11434| OLL
  TEAM -->|HTTPS :443| WZ
```

🎥 **[Watch Project Demo Video on Google Drive](https://drive.google.com/file/d/1llb2QWFWhH8WWS0a0qEok-_szbYb648B/view?usp=drive_link)**

## Project status

| Area | Owner | Status |
|---|---|---|
| Architecture, data source inventory, retention plan | Jana Tamer | Done (design for a 500-employee company) |
| Phishing SOAR playbook | Jana Tamer | Done (design, not executed in the lab) |
| Log forwarding: Windows and Linux agents | Ahmed Alaa | Done |
| Log normalization and field mapping | Ahmed Alaa | Done |
| SOC KPI definitions | Ahmed Alaa | Done; dashboard panels still to build |
| Ollama workflow (summary, investigation prompts, draft report) | Ahmed Alaa & Mahmoud Emam| Tested on a sample alert; real alerts pending |
| Brute force rules 100100, 100101 | Jana Rageb | Live alerts and Ruleset Test |
| Suspicious login (RDP) rule 100110 | Jane Rageb | Ruleset Test only |
| Explicit credentials rule 100120 | Jana Rageb | Live (noisy) and Ruleset Test |
| Persistence rules 100201 to 100203, exfiltration rule 100204 | Hazeem Said | Ruleset Test (simulated events); live tests pending |
| Triage reports | Jana Rageb, Hazeem Said | See `docs/person3`, `docs/person4` |
| MITRE ATT&CK mapping and coverage map | Jana Hady | Done (7 techniques) |
| Threat intelligence enrichment | Jana Hady | Done (one external IP researched) |

## Custom detection rules

| Rule | Detection | Level | MITRE ATT&CK |
|---|---|---|---|
| 100101 (parent 100100) | Brute force: 5 failed logons (4625) for the same user and IP in 60 s | 10 | T1110 |
| 100110 | Remote Interactive (RDP) logon, Event 4624 type 10 | 7 | T1021.001 |
| 100120 | Explicit credentials used, Event 4648 (indicator only) | 8 | T1078 |
| 100201 | Cron job file created or modified | 10 | T1053.003 |
| 100202 | SSH authorized_keys modified | 10 | T1098.004 |
| 100203 | New systemd service | 10 | T1543.002 |
| 100204 | Outbound file transfer (curl --upload-file, scp) | 8 | T1048 |

The rules file exported from the server goes in [`rules/`](rules/).

## Repository layout

```
docs/Jana Tamer/   architecture, data source inventory, retention plan, SOAR playbook
docs/Ahmed Alaa/   normalization, field mapping, KPI definitions, Ollama workflow
docs/Jana Rageb/   rules, pseudocode, tests, triage report
docs/Hazeem Said/   rules, tests, tuning plan, triage reports
docs/Jana Hady/   MITRE mapping, coverage map, threat intelligence report
rules/          local_rules.xml exported from the Wazuh server
scripts/        helper scripts (for example the Ollama alert analysis script)
screenshots/    evidence images (no credentials, emails or public IPs)
presentation/   project slides
```

## Known limitations

- Sysmon is installed on the Windows VM, but forwarding its events into Wazuh has not been verified.
- Windows logons typed on the VM show source IP 127.0.0.1, so they are not external attackers.
- Rule 100120 is noisy (it also fires on SSH logons handled by sshd.exe).
- MTTD, MTTR and closure rate are not computed by Wazuh. They need the triage sheet filled in by the analysts.
- The Ollama model is small (1.5B) and its output must be reviewed by an analyst.

## Team

| Member | Role |
|---|---|
| `Jana Tamer` | Person 1: architecture, inventory, retention, EDR playbook |
| `Ahmed Alaa` | Person 2: log onboarding, normalization, KPIs, Ollama workflow |
| `Jana Ragahb` | Person 3: detection rules (part 1) and triage |
| `Hazeem said` | Person 4: detection rules (part 2) and triage |
| `Jana Hady` | Person 5: MITRE ATT&CK and threat intelligence |


