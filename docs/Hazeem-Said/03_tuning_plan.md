# Linux Detection Rule Tuning Plan

Only record alert counts that you actually counted in Wazuh Discover. Do not fill in estimated or invented numbers.

| Rule | Problem observed | Proposed change | Before (observed count) | After (observed count) |
|---|---|---|---:|---:|
| 100201 | May fire on legitimate package-created cron files | Consider excluding known legitimate paths, after validating scope | TODO | TODO |
| 100204 | Administrators may use scp/curl for legitimate transfers | Consider restricting detection to unusual destinations or context, after validation | TODO | TODO |
| 100202 | Legitimate SSH key administration | TODO: tune based on observed false positives | TODO | TODO |
| 100203 | Legitimate service installation/maintenance | TODO: tune based on observed false positives | TODO | TODO |

## False-negative limitations
- Commands not run with sudo may not be detected by these rules because the playbook says the rules match sudo commands in the auth log.
- TODO: Add other limitations confirmed during testing.

## Validation
TODO: Explain how each proposed change was tested and compare actual before/after results. If no tuning was applied, say **proposed only; not implemented**.
