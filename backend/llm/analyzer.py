import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_ollama(model, prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()

    return data["response"]


def analyze_logs(log_text):

    prompt = f"""
You are AURA.

Analyze this log.

Return ONLY valid JSON.

Format:
{{
    "error_type": "",
    "root_cause": "",
    "severity": "",
    "fix": "",
    "safe_command": ""
}}

Log:
{log_text}
"""

    result = ask_ollama(
        "phi3:mini",
        prompt
    )

    return json.loads(result)