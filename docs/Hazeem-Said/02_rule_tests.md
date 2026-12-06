# Linux Rule Tests

The playbook says these rules were previously tested with simulated events in Ruleset Test and that live tests are pending. It identifies the Azure Linux agent as `linux-azure-01`. Verify that the agent is currently active before testing.

## Live test procedure

SSH to the Azure Linux VM. Record the time in Cairo before each test (or record the VM time and document its timezone).

```bash
date '+%Y-%m-%d %H:%M:%S %Z'
sudo touch /etc/cron.d/lab-test
```

```bash
date '+%Y-%m-%d %H:%M:%S %Z'
sudo touch ~/.ssh/authorized_keys
```

```bash
date '+%Y-%m-%d %H:%M:%S %Z'
sudo systemctl daemon-reload
```

```bash
date '+%Y-%m-%d %H:%M:%S %Z'
echo lab-test > /tmp/lab.txt
curl -m 5 --upload-file /tmp/lab.txt http://example.com/
```

## Cleanup

```bash
sudo rm -f /etc/cron.d/lab-test /tmp/lab.txt
```

**Safety warning:** `touch` only updates the file timestamp; it does not change the content of `authorized_keys`. Do not edit or empty `authorized_keys`, because this could lock you out of the VM.

## Discover query

Wait approximately one minute, then search:
```text
agent.name: linux-azure-01 and rule.id: (100201 or 100202 or 100203 or 100204)
```

If a rule does not fire, collect the relevant real log line using:
```bash
sudo tail -n 20 /var/log/auth.log
```
Then use Ruleset Test to identify which phase fails. Do not paste secrets or sensitive infrastructure details into the repository.

## Results

| Rule | Command run | Actual result | Evidence |
|---|---|---|---|
| 100201 | `sudo touch /etc/cron.d/lab-test` | TODO: live alert / Ruleset Test only / no match | `screenshots/p4_01` |
| 100202 | `sudo touch ~/.ssh/authorized_keys` | TODO | `screenshots/p4_02` |
| 100203 | `sudo systemctl daemon-reload` | TODO | `screenshots/p4_03` |
| 100204 | `curl --upload-file ...` | TODO | `screenshots/p4_04` |

## Evidence
For each rule, save a Discover alert screenshot and JSON-tab screenshot if a live alert appears. If live testing fails, save the Ruleset Test screenshot and state the limitation.
