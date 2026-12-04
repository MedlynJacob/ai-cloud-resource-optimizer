import json
import os
import urllib.request
from datetime import datetime, timezone

OLLAMA_URL = "http://host.docker.internal:11434/api/generate"
MODEL_NAME = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

def build_recommendation_prompt(resource_report, anomaly_report):
    verified_findings = prepare_verified_findings(anomaly_report)
    prompt_data = {
        "resource_report": resource_report,
        "verified_anomaly_findings": verified_findings
    }
    

    return f"""
You are an AI cloud resource optimization assistant.

Analyze the following monitoring data:

{json.dumps(prompt_data, indent=2)}

Instructions:
1. Treat verified_anomaly_findings as the authoritative source of detected issues.
2. Each finding marked EXCEEDS_THRESHOLD has already been verified by Python.
3. Do not recalculate, reinterpret, or contradict threshold comparisons.
4. Explain what each verified finding means for cloud resource performance.
5. Use resource_report only for additional context.
6. Do not invent measurements, thresholds, container names, or incidents.
7. CPU usage is measured in CPU cores.
8. Memory usage is measured in MiB.
9. API latency is measured in seconds.
10. Suggest practical investigation or optimization steps supported by the findings.
11. Distinguish observed facts from possible causes.
12. If there are no verified findings, state that no threshold violations were detected.
13. Do not claim that you have executed infrastructure changes.
14. Keep recommendations concise and actionable.

Return your response using these sections:
- Overall Assessment
- Observations
- Recommended Actions
- Expected Benefits
"""

def prepare_verified_findings(anomaly_report):
    verified_findings = []

    for anomaly in anomaly_report.get("anomalies", []):
        verified_findings.append({
            "resource": anomaly.get("resource"),
            "observed_value": anomaly.get("value"),
            "threshold": anomaly.get("threshold"),
            "condition": "EXCEEDS_THRESHOLD"
        })

    return {
        "status": anomaly_report.get("status"),
        "anomaly_count": anomaly_report.get("anomaly_count"),
        "verified_findings": verified_findings
    }

def generate_recommendation(prompt):
    request_data = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    request_body = json.dumps(request_data).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=request_body,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["response"].strip()


def get_recommendations(resource_report, anomaly_report):
    verified_findings = prepare_verified_findings(anomaly_report)

    prompt = build_recommendation_prompt(
        resource_report,
        anomaly_report
    )

    try:
        recommendations = generate_recommendation(prompt)

        return {
            "status": "success",
            "model": MODEL_NAME,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "verified_findings": verified_findings,
            "recommendations": recommendations
        }

    except Exception as exc:
        return {
            "status": "error",
            "model": MODEL_NAME,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "verified_findings": verified_findings,
            "error": str(exc)
        }