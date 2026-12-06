# Windows Detection Rules – Logic

This document covers the Person 3 rule IDs specified in the team playbook. **Copy the exact XML from the actual server rules file**; do not reconstruct or guess the XML.

## Rule 100100 – Windows failed-logon base event
- **Goal:** Provide the base detection event for failed Windows logons.
- **Trigger event:** Windows Security Event ID 4625.
- **Logic:** TODO: Verify the actual rule conditions and decoder from `local_rules.xml`.
- **Level:** TODO: copy actual level.
- **MITRE:** TODO: verify actual tags.
- **Pseudocode:** If a Windows failed-logon event (4625) is received, generate the base event used by the brute-force correlation rule.
- **False positives:** Legitimate users mistyping passwords; service accounts with stale passwords.
- **False negatives:** Events not collected or not decoded as expected.
- **Exact XML:**
```xml
TODO: Paste the exact Rule 100100 XML from the server.
```

## Rule 100101 – Brute force
- **Goal:** Detect password guessing against a Windows account.
- **Trigger event:** Event 4625, associated with base rule 100100.
- **Logic from playbook:** 5 or more failures in 60 seconds, for the same user and source IP.
- **Level:** 10 (verify against actual XML).
- **MITRE:** T1110 (verify actual tags).
- **Pseudocode:**
```text
IF event_id == 4625
  count failures per (user, src_ip) in the last 60 seconds
  IF count >= 5
    THEN alert level 10
```
- **False positives:** User mistyping a password; service accounts with an old password.
- **False negatives:** Slow attacks (for example, one attempt per minute); password spraying across many users.
- **Exact XML:**
```xml
TODO: Paste the exact Rule 100101 XML from the server.
```

## Rule 100110 – Suspicious RDP login
- **Goal:** Detect a suspicious Remote Desktop logon.
- **Trigger event from playbook:** Event 4624, logon type 10.
- **Logic:** TODO: copy actual conditions from XML.
- **Level:** TODO.
- **MITRE:** T1021.001 (verify actual tags).
- **Pseudocode:** If a successful Windows logon event has logon type 10 and meets the configured rule conditions, generate an alert.
- **False positives:** Legitimate administrator RDP sessions.
- **False negatives:** RDP logons not collected, or logon type/decoder mismatch.
- **Exact XML:**
```xml
TODO: Paste the exact Rule 100110 XML from the server.
```

## Rule 100120 – Explicit credentials
- **Goal:** Detect use of explicit credentials.
- **Trigger event from playbook:** Event 4648.
- **Logic:** TODO: copy actual conditions from XML.
- **Level:** TODO.
- **MITRE:** T1078 (verify actual tags).
- **Pseudocode:** If an Event 4648 is received and matches the configured conditions, generate an alert.
- **False positives / noise:** The playbook notes this rule is noisy. TODO: document observed legitimate activity.
- **False negatives:** Events not collected or rule conditions too narrow.
- **Exact XML:**
```xml
TODO: Paste the exact Rule 100120 XML from the server.
```

## Verification
- [ ] Rule IDs and levels match the actual XML.
- [ ] Threshold and time window for 100101 match the actual XML.
- [ ] MITRE tags match the actual XML.
- [ ] No XML has been invented or copied from an unverified source.
