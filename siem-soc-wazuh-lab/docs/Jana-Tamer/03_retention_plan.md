# Log Retention Plan

## Retention tiers

Complete the periods and storage types based on the project requirements and applicable organizational/compliance requirements. The values below are intentionally left as TODOs because the playbook does not prescribe retention durations.

| Tier | Retention period | Storage type | Purpose | Sources |
|---|---|---|---|---|
| Hot | TODO days | TODO (e.g. searchable indexed storage) | Fast investigation and recent alert analysis | TODO |
| Warm | TODO days | TODO | Historical investigation with lower cost | TODO |
| Cold | TODO days | TODO | Long-term searchable or retrievable records | TODO |
| Archive | TODO days/years | TODO (e.g. offline/object archive) | Long-term preservation | TODO |

## Storage estimate

Use the formula required by the playbook:

`storage = events per second x average event size x 86400 x retention days x index overhead / compression`

### Assumptions
- Number of sources: **TODO**
- Aggregate events per second: **TODO**
- Average event size in bytes: **TODO**
- Retention days used in this estimate: **TODO**
- Index overhead factor: **TODO**
- Compression factor: **TODO**

### Calculation
`TODO: Substitute the assumptions into the formula and show the arithmetic, units, and final estimate.`

## Compliance and rationale
TODO: Explain why each retention period is appropriate for the organization's legal, regulatory, contractual, and investigation needs. Do not claim compliance with a regulation unless it has been confirmed.

## Limitations
TODO: State that this is an estimate and identify assumptions that could change actual storage consumption.
