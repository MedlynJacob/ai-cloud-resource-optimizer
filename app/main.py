from prometheus_fastapi_instrumentator import Instrumentator
from fastapi import FastAPI
from datetime import datetime, timezone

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
