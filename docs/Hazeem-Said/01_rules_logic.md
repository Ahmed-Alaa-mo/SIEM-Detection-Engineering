# Linux Detection Rules – Logic

Rules assigned to Person 4: 100201 (cron), 100202 (SSH authorized_keys), 100203 (new systemd service), and 100204 (outbound file transfer with curl or scp).

**Important limitation from the playbook:** These rules match sudo commands in the auth log, so they only see commands run with sudo. Copy exact XML from the actual server file; do not invent XML.

## Rule 100201 – Cron
- Goal: Detect a change related to a cron file.
- Trigger / logic: TODO: verify exact auth-log pattern and XML conditions.
- Level: TODO.
- MITRE: T1053.003 (verify actual tag).
- Pseudocode: TODO.
- False positives: Legitimate package or administrator cron changes.
- False negatives: Activity not logged through the sudo/auth-log path; non-matching command patterns.
- Exact XML:
```xml
TODO: Paste exact XML.
```

## Rule 100202 – SSH authorized_keys
- Goal: Detect a change to an SSH `authorized_keys` file.
- Trigger / logic: TODO: verify exact auth-log pattern and XML conditions.
- Level: TODO.
- MITRE: T1098.004 (verify actual tag).
- Pseudocode: TODO.
- False positives: Legitimate SSH key administration.
- False negatives: Changes not made through sudo or not represented in collected auth logs.
- Exact XML:
```xml
TODO: Paste exact XML.
```

## Rule 100203 – New systemd service
- Goal: Detect creation or modification of a systemd service.
- Trigger / logic: TODO: verify exact auth-log pattern and XML conditions.
- Level: TODO.
- MITRE: T1543.002 (verify actual tag).
- Pseudocode: TODO.
- False positives: Legitimate service installation or administration.
- False negatives: Changes not represented in the monitored sudo/auth-log events.
- Exact XML:
```xml
TODO: Paste exact XML.
```

## Rule 100204 – Outbound file transfer
- Goal: Detect outbound file transfer activity using curl or scp.
- Trigger / logic: TODO: verify exact auth-log pattern and XML conditions.
- Level: TODO.
- MITRE: T1048 (verify actual tag).
- Pseudocode: TODO.
- False positives: Legitimate administrator file transfers and backups.
- False negatives: Other transfer tools, destinations, or commands outside the monitored log pattern.
- Exact XML:
```xml
TODO: Paste exact XML.
```

## Verification
- [ ] Exact rule XML copied from `local_rules.xml`.
- [ ] Rule IDs, levels, conditions, and MITRE tags checked.
- [ ] sudo/auth-log limitation explained accurately.
