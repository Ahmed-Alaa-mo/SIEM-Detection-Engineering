# MITRE ATT&CK Mapping

The project playbook lists seven techniques. Verify every technique name and tactic on the official MITRE ATT&CK site, and compare the tags with the actual rules XML. Ask Persons 3 and 4 for the exported `local_rules.xml`.

Suggested command from the playbook:
```bash
grep -n -A3 '<mitre>' local_rules.xml
```

| Rule | What it detects | Technique ID | Technique name (verify) | Tactic (verify) | Why this mapping |
|---|---|---|---|---|---|
| 100101 | 5 failed logons in 60 seconds | T1110 | Brute Force | Credential Access | Repeated password guesses |
| 100110 | RDP logon | T1021.001 | Remote Services: RDP | Lateral Movement | Remote interactive access |
| 100120 | Explicit credentials | T1078 | Valid Accounts | TODO: verify | TODO: explain based on rule behavior |
| 100201 | Cron file change | T1053.003 | Scheduled Task/Job: Cron | Persistence | Cron can provide scheduled execution |
| 100202 | authorized_keys change | T1098.004 | Account Manipulation: SSH Authorized Keys | Persistence | SSH key addition can maintain access |
| 100203 | New systemd service | T1543.002 | Create or Modify System Process: Systemd Service | Persistence | A service can provide persistent execution |
| 100204 | Outbound file transfer | T1048 | Exfiltration Over Alternative Protocol | Exfiltration | Potential transfer of data out of the environment |

## Verification checklist
- [ ] Obtain actual `local_rules.xml` from the lab.
- [ ] Compare rule IDs and `<mitre>` tags with this table.
- [ ] Verify exact technique names and tactics on `attack.mitre.org`.
- [ ] Correct any mismatch and record the source/date checked.
- [ ] Explain mappings based on what each rule actually detects, not just its label.

## Sources checked
TODO: Add the official MITRE ATT&CK technique URLs and Cairo lookup date.
