# Windows Rule Tests

The playbook states that 100101 and 100120 have live alerts, while 100110 is Ruleset Test only unless a real RDP test is performed. Verify current lab state and record only what you observe.

## Test procedure for Rule 100101
On the Windows VM, open PowerShell as Administrator.

Record the time first:
```powershell
Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
```

Generate the test failures as instructed by the playbook:
```powershell
1..6 | ForEach-Object { net use \\127.0.0.1\IPC$ /user:fakeuser wrongpass }
```

In Wazuh Discover, search:
```text
rule.id: (100100 or 100101)
```

TODO: Record the actual result, alert ID, event time, detection time, and screenshot filenames. Do not include sensitive values in this repository.

## Ruleset Test procedure
Copy the `full_log` value from a real alert JSON (Event 4625, 4624, or 4648) and paste it into Dashboard → Ruleset Test. Capture the pre-decoding, decoding, and rule-matching phases where relevant.

## Test results

| Rule | Test method | Actual result | Evidence |
|---|---|---|---|
| 100101 | Live test: six failed logons | TODO: record observed result | `screenshots/p3_01_brute_force_alert.png`, `screenshots/p3_02_brute_force_json.png` |
| 100110 | Ruleset Test; live RDP only if performed | TODO: matched / not matched / not tested | `screenshots/p3_03_ruleset_test_100110.png` |
| 100120 | Live test and/or Ruleset Test | TODO: record observed result and noise | `screenshots/p3_04_ruleset_test_100120.png` |

## Rule 100110 live-test note
If no real RDP logon was performed, explicitly state: **Ruleset Test only; live test not performed**.

## Rule 100120 tuning notes
- Observed noise: TODO.
- One proposed tuning idea: TODO, based on the actual events and rule logic.

## Evidence checklist
- [ ] `p3_01_brute_force_alert.png`
- [ ] `p3_02_brute_force_json.png`
- [ ] `p3_03_ruleset_test_100110.png`
- [ ] `p3_04_ruleset_test_100120.png`
