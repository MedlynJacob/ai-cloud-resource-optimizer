from datetime import datetime, timezone
import json
from urllib.request import urlopen
from urllib.parse import urlencode
import math

PROMETHEUS_URL = "http://prometheus:9090"


def query_prometheus(query: str):
    """Execute an instant query against the Prometheus API."""

    params = urlencode({"query": query})
    url = f"{PROMETHEUS_URL}/api/v1/query?{params}"

    with urlopen(url, timeout=5) as response:
        result = json.loads(response.read().decode("utf-8"))

    if result.get("status") != "success":
        raise RuntimeError("Prometheus query failed")

    return result["data"]["result"]

def get_container_cpu_usage():
    """Get CPU usage in cores for each Docker container."""

    query = """
    sum by (id) (
        rate(container_cpu_usage_seconds_total{
            id=~"/docker/[0-9a-f]{64}"
        }[1m])
    )
    """

    return query_prometheus(query)


def get_container_memory_usage():
    """Get container memory usage in MiB."""

    query = """
    container_memory_working_set_bytes{
        id=~"/docker/[0-9a-f]{64}"
    } / 1024 / 1024
    """

    return query_prometheus(query)


def get_api_request_rate():
    """Get the API request rate per second over the last minute."""

    query = """
    sum(
        rate(http_requests_total{
            job="fastapi",
            handler!="/metrics"
        }[1m])
    )
    """

    return query_prometheus(query)


def get_api_average_latency():
    """Get average API request latency in seconds."""

    query = """
    sum(rate(http_request_duration_seconds_sum{
        job="fastapi",
        handler!="/metrics"
    }[5m]))
    /
    sum(rate(http_request_duration_seconds_count{
        job="fastapi",
        handler!="/metrics"
    }[5m]))
    """

    return query_prometheus(query)


def get_api_p95_latency():
    """Get the 95th percentile API request latency in seconds."""

    query = """
    histogram_quantile(
        0.95,
        sum by (le) (
            rate(http_request_duration_seconds_bucket{
                job="fastapi",
                handler!="/metrics"
            }[5m])
        )
    )
    """

    return query_prometheus(query)

def get_resource_report():
    """Collect all monitoring metrics into one resource report."""

    cpu_data = get_container_cpu_usage()
    memory_data = get_container_memory_usage()

    request_rate_data = get_api_request_rate()
    average_latency_data = get_api_average_latency()
    p95_latency_data = get_api_p95_latency()

    # Convert container metrics into dictionaries.
    cpu_usage = {
        item["metric"]["id"].split("/")[-1][:12]: float(item["value"][1])
        for item in cpu_data
    }

    memory_usage = {
        item["metric"]["id"].split("/")[-1][:12]: float(item["value"][1])
        for item in memory_data
    }

    # Combine CPU and memory readings by container ID.
    container_ids = set(cpu_usage) | set(memory_usage)

    containers = [
        {
            "container_id": container_id,
            "cpu_cores": cpu_usage.get(container_id),
            "memory_mib": memory_usage.get(container_id)
        }
        for container_id in sorted(container_ids)
    ]

    # Extract API metrics.
    def extract_value(data):
        if not data:
            return None

        value = float(data[0]["value"][1])

        if not math.isfinite(value):
            return None

        return value

    return {
        "status": "success",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "resources": {
            "containers": containers,
            "api": {
                "request_rate_per_second": extract_value(request_rate_data),
                "average_latency_seconds": extract_value(average_latency_data),
                "p95_latency_seconds": extract_value(p95_latency_data)
            }
        }
    }

# if __name__ == "__main__":
#     result = query_prometheus("up")
#     print(json.dumps(result, indent=2))

# if __name__ == "__main__":
#     print("CONTAINER CPU USAGE")
#     print(json.dumps(get_container_cpu_usage(), indent=2))

#     print("\nCONTAINER MEMORY USAGE")
#     print(json.dumps(get_container_memory_usage(), indent=2))

#     print("\nAPI REQUEST RATE")
#     print(json.dumps(get_api_request_rate(), indent=2))

#     print("\nAPI AVERAGE LATENCY")
#     print(json.dumps(get_api_average_latency(), indent=2))

#     print("\nAPI P95 LATENCY")
#     print(json.dumps(get_api_p95_latency(), indent=2))

if __name__ == "__main__":
    print(json.dumps(get_resource_report(), indent=2))