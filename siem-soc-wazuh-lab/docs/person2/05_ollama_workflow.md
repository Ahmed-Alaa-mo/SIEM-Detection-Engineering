# AI-assisted triage with Ollama

## Design

`Wazuh alert (alerts.json) -> Python script -> prompt template -> Ollama (qwen2.5:1.5b on vm-ollama-soc, over an SSH tunnel) -> analyst reviews`

The model is self-hosted. The intended workflow keeps alert data on the lab infrastructure rather than sending it to a third-party model API.

## Prompt templates

1. **Summary:** You are a SOC analyst. Summarize this Wazuh alert in 3 short sentences: what happened, which host, how serious. Use only facts in the alert.
2. **Investigation questions:** You are a SOC analyst. From this Wazuh alert, list 5 investigation questions and the log or tool to check for each.
3. **Draft report:** Draft a short incident report with these headings: Title, Summary, Evidence, Impact, Recommended actions. Use only facts in this Wazuh alert.

The script in `scripts/ollama_analyze_alert.py` implements these three prompt modes.

![Ollama Response](../../screenshots/ollama)

## Limits

- The model is small (1.5B), so output can be wrong or generic.
- The analyst reviews every output and makes the decision.
- Status: **Not tested with a sample or real alert yet.**
