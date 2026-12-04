from datetime import datetime, timezone


# Initial demonstration thresholds.
# These can be adjusted as we learn more about the workload.
THRESHOLDS = {
    "container_cpu_cores": 0.8,
    "container_memory_mib": 1024,
    "api_average_latency_seconds": 0.2,
    "api_p95_latency_seconds": 0.5
}


def detect_anomalies(resource_report):
    """Identify resource measurements exceeding configured thresholds."""

    anomalies = []

    containers = resource_report["resources"]["containers"]
    api = resource_report["resources"]["api"]

    # Check container CPU and memory.
    for container in containers:

        container_id = container["container_id"]

        cpu = container["cpu_cores"]
        memory = container["memory_mib"]

        if cpu is not None and cpu > THRESHOLDS["container_cpu_cores"]:
            anomalies.append({
                "severity": "warning",
                "metric": "container_cpu_cores",
                "container_id": container_id,
                "observed_value": cpu,
                "threshold": THRESHOLDS["container_cpu_cores"],
                "message": "Container CPU usage is above the configured threshold."
            })

        if memory is not None and memory > THRESHOLDS["container_memory_mib"]:
            anomalies.append({
                "severity": "warning",
                "metric": "container_memory_mib",
                "container_id": container_id,
                "observed_value": memory,
                "threshold": THRESHOLDS["container_memory_mib"],
                "message": "Container memory usage is above the configured threshold."
            })

    # Check API latency.
    average_latency = api["average_latency_seconds"]
    p95_latency = api["p95_latency_seconds"]

    if (
        average_latency is not None
        and average_latency > THRESHOLDS["api_average_latency_seconds"]
    ):
        anomalies.append({
            "severity": "warning",
            "metric": "api_average_latency_seconds",
            "observed_value": average_latency,
            "threshold": THRESHOLDS["api_average_latency_seconds"],
            "message": "Average API latency is above the configured threshold."
        })

    if (
        p95_latency is not None
        and p95_latency > THRESHOLDS["api_p95_latency_seconds"]
    ):
        anomalies.append({
            "severity": "warning",
            "metric": "api_p95_latency_seconds",
            "observed_value": p95_latency,
            "threshold": THRESHOLDS["api_p95_latency_seconds"],
            "message": "P95 API latency is above the configured threshold."
        })

    return {
        "status": "warning" if anomalies else "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "anomaly_count": len(anomalies),
        "anomalies": anomalies
    }

if __name__ == "__main__":
    from app.resource_analyzer import get_resource_report
    import json

    report = get_resource_report()
    result = detect_anomalies(report)

    print(json.dumps(result, indent=2))