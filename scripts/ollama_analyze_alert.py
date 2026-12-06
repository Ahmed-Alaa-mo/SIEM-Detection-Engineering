#!/usr/bin/env python3
import json, sys, urllib.request

URL = 'http://localhost:11434/api/generate'
MODEL = 'qwen2.5:1.5b'
PROMPTS = {
  'summary': 'You are a SOC analyst. Summarize this Wazuh alert in 3 short sentences: what happened, which host, how serious. Use only facts in the alert. Alert: ',
  'questions': 'You are a SOC analyst. From this Wazuh alert, list 5 investigation questions and the log or tool to check for each. Alert: ',
  'report': 'Draft a short incident report with these headings: Title, Summary, Evidence, Impact, Recommended actions. Use only facts in this Wazuh alert. Alert: ',
}

def ask(prompt):
    body = json.dumps({'model': MODEL, 'prompt': prompt, 'stream': False}).encode()
    req = urllib.request.Request(URL, data=body, headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=600))['response']

if len(sys.argv) != 3 or sys.argv[2] not in PROMPTS:
    print('usage: ollama_analyze_alert.py ALERT_FILE summary|questions|report')
    sys.exit(1)

alert = open(sys.argv[1]).readline().strip()[:4000]
print(ask(PROMPTS[sys.argv[2]] + alert))
