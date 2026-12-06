# Threat Intelligence Report

## Method
- Lookup date/time (Cairo): TODO
- Public sources used: TODO (for example, VirusTotal, AbuseIPDB, URLhaus, Shodan)
- Source of each IOC: TODO (public feed or an external IOC from a real alert)
- Important scope note: Lab IPs such as private `192.168.x.x` addresses and `127.0.0.1` do not have meaningful public reputation. The playbook asks for public indicators. State clearly that selected indicators came from public feeds, not from attacks against the lab.

## IOC enrichment

Use 3–5 public IOCs. Look up each IOC in at least two sources and copy the results accurately as displayed. Do not invent detection counts, confidence scores, country, or ASN.

| IOC | Type | Source of IOC | VirusTotal (detections) | AbuseIPDB (confidence) | Country / ASN | Verdict |
|---|---|---|---|---|---|---|
| TODO | IP / domain | TODO | TODO | TODO | TODO | Malicious / suspicious / clean / inconclusive |
| TODO | IP / domain | TODO | TODO | TODO | TODO | TODO |
| TODO | IP / domain | TODO | TODO | TODO | TODO | TODO |

## Link to our rules
For each IOC, explain which rule could observe related activity if the IOC appeared in the lab (for example, Rule 100101 for a brute-force source IP) and what an analyst should do. Do not imply that a rule performs reputation lookups unless it actually does.

TODO: Add IOC-by-IOC discussion.

## Recommendations
- TODO: Recommend block, monitor, or ignore for each IOC, with evidence and confidence.
- TODO: Explain who should approve blocking and how false positives would be handled.

## Limitations
Reputation data changes over time; these lookups are a snapshot. Different sources may disagree, and a clean result does not prove an indicator is safe.

## Evidence screenshots
Save one screenshot per IOC lookup page. Suggested naming:
- `screenshots/p5_02_ioc1_virustotal.png`
- `screenshots/p5_03_ioc1_abuseipdb.png`
- `screenshots/p5_04_ioc2_virustotal.png`
- TODO: Continue consistent numbering for the remaining lookups.

TODO: Link each screenshot and confirm that it shows the exact IOC searched and the lookup result.
