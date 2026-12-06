# AI-assisted triage with Ollama

## Design

`Wazuh alert (alerts.json) -> Python script -> prompt template -> Ollama (qwen2.5:1.5b on vm-ollama-soc, over an SSH tunnel) -> analyst reviews`

The model is self-hosted. The intended workflow keeps alert data on the lab infrastructure rather than sending it to a third-party model API.

## Setup and verification

**Status: In progress — no Ollama connectivity or model output has been supplied yet.**

On the Wazuh server, open the SSH tunnel used in the lab and test:

```bash
curl -s http://localhost:11434/api/tags
```

Verify that the response lists `qwen2.5:1.5b` before running the script.

## Prompt templates

1. **Summary:** You are a SOC analyst. Summarize this Wazuh alert in 3 short sentences: what happened, which host, how serious. Use only facts in the alert.
2. **Investigation questions:** You are a SOC analyst. From this Wazuh alert, list 5 investigation questions and the log or tool to check for each.
3. **Draft report:** Draft a short incident report with these headings: Title, Summary, Evidence, Impact, Recommended actions. Use only facts in this Wazuh alert.

The script in `scripts/ollama_analyze_alert.py` implements these three prompt modes.

## Example

- Input alert (sanitized): TODO
- Summary output: TODO — screenshot `p2_15_ollama_summary.png`
- Investigation questions output: TODO — screenshot `p2_16_ollama_questions.png`
- Draft report output: TODO — screenshot `p2_17_ollama_report.png`

Before adding any alert or output to the repository, replace real public IP addresses and email addresses with placeholders. **Do not commit `alerts.json`, credentials, keys, or passwords.**

## Limits

- The model is small (1.5B), so output can be wrong or generic.
- The analyst reviews every output and makes the decision.
- Status: **Not tested with a sample or real alert yet.**
