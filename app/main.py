from prometheus_fastapi_instrumentator import Instrumentator
from fastapi import FastAPI
from datetime import datetime, timezone
from fastapi import HTTPException
from app.resource_analyzer import get_resource_report
from app.anomaly_detector import detect_anomalies
from app.recommendation_agent import get_recommendations

# Initialize the application
app = FastAPI(
    title="AI Cloud Resource Optimizer",
    description="An intelligent cloud resource monitoring and optimization system",
    version="1.0.0"
)

# Set up Prometheus monitoring for metric collection
Instrumentator().instrument(app).expose(app)

@app.get("/")
def root():
    return {
        "message": "AI Cloud Resource Optimizer is running!",
        "system": "Cloud Resource Optimization Platform",
        "status": "active"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/api/v1/system/info")
def system_info():
    return {
        "project": "AI Cloud Resource Optimizer",
        "version": "1.0.0",
        "components": [
            "Application Monitoring",
            "Resource Analysis",
            "AI Optimization Agent",
            "Automated Scaling"
        ],
        "status": "initializing"
    }

@app.get("/api/v1/resources/report")
def resource_report():
    try:
        return get_resource_report()

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Resource monitoring unavailable: {exc}"
        )

@app.get("/api/v1/resources/anomalies")
def resource_anomalies():
    try:
        report = get_resource_report()
        return detect_anomalies(report)

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Anomaly detection unavailable: {exc}"
        )

@app.get("/api/v1/resources/recommendations")
def resource_recommendations():
    try:
        report = get_resource_report()
        anomaly_report = detect_anomalies(report)

        return get_recommendations(report, anomaly_report)

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Resource recommendations unavailable: {exc}"
        )