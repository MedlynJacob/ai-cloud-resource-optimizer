
<div align="center">

# ⚡ AI CLOUD RESOURCE OPTIMIZER

### `YOUR INFRASTRUCTURE. UNDER INTELLIGENT SURVEILLANCE.`

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![Prometheus](https://img.shields.io/badge/Prometheus-Monitoring-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)](https://prometheus.io/)
[![Grafana](https://img.shields.io/badge/Grafana-Observability-F46800?style=for-the-badge&logo=grafana&logoColor=white)](https://grafana.com/)
[![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black?style=for-the-badge)](https://ollama.com/)

<br/>

**[ SYSTEM STATUS: OPERATIONAL ]**

*An AI-powered resource monitoring and optimization system that observes infrastructure, detects anomalies, and generates intelligent recommendations.*

</div>

---

## ▰ 00. SYSTEM BOOT

> `INITIALIZING CLOUD RESOURCE INTELLIGENCE...`

Cloud infrastructure generates continuous streams of resource metrics. Understanding these metrics, identifying unusual behavior, and deciding what to optimize can become difficult without proper monitoring and analysis.

**AI Cloud Resource Optimizer** brings monitoring, deterministic anomaly detection, and local LLM-powered recommendations together in one system.

The platform collects resource metrics, analyzes system behavior, identifies potential resource issues, and uses an AI agent to translate verified findings into actionable recommendations.

**Core objective:** Move from raw infrastructure metrics to meaningful operational insights.

---

## ▰ 01. MISSION OBJECTIVES

| Mission | Description | Status |
|---|---|---|
| Resource Surveillance | Collect CPU, memory, and performance metrics | COMPLETE |
| Metrics Pipeline | Monitor services through Prometheus | COMPLETE |
| Container Monitoring | Collect container metrics using cAdvisor | COMPLETE |
| Visual Command Center | Visualize metrics in Grafana | COMPLETE |
| Anomaly Detection | Identify threshold-based resource anomalies | COMPLETE |
| AI Intelligence Layer | Generate recommendations using a local LLM | COMPLETE |
| Automated Scaling | Execute approved infrastructure changes | LOCKED |
| Cloud Provisioning | Integrate cloud provisioning workflows | LOCKED |

---

## ▰ 02. SYSTEM ARCHITECTURE

`OPERATION FLOW // RESOURCE INTELLIGENCE PIPELINE`

```text
                 ┌──────────────────────┐
                 │   Docker Containers  │
                 │   FastAPI Service    │
                 └──────────┬───────────┘
                            │
                    Resource Metrics
                            │
                 ┌──────────▼───────────┐
                 │       cAdvisor       │
                 │  Container Metrics   │
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │      Prometheus      │
                 │   Metrics Storage    │
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │   Resource Analyzer  │
                 │    Python + FastAPI  │
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │   Anomaly Detector   │
                 │ Threshold Validation│
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │  Recommendation Agent│
                 │    Ollama + LLM      │
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │  AI Recommendations  │
                 │   FastAPI Response   │
                 └──────────────────────┘

             Grafana → Monitoring Dashboard
```

### Technology Arsenal

| Component | Technology | Purpose |
|---|---|---|
| Backend | Python, FastAPI | API and application logic |
| Containerization | Docker, Docker Compose | Service deployment |
| Monitoring | Prometheus | Metrics collection and querying |
| Container Metrics | cAdvisor | Container-level monitoring |
| Visualization | Grafana | Monitoring dashboards |
| Anomaly Detection | Python | Threshold-based validation |
| AI Agent | Ollama, Llama 3.2:3b | Intelligent recommendations |

---

## ▰ 03. INTELLIGENCE CORE

### ◈ Resource Analyzer

Collects and analyzes infrastructure metrics through Prometheus queries.

Metrics include:
- Container CPU utilization
- Container memory consumption
- API request rate
- Average request latency
- P95 request latency

### ◈ Anomaly Detection Engine

Uses Python-based threshold checks to identify potential resource issues.

Current detection thresholds:

| Metric | Threshold |
|---|---:|
| CPU Usage | 0.8 cores |
| Memory Usage | 1024 MiB |
| Average Latency | 0.2 seconds |
| P95 Latency | 0.5 seconds |

These thresholds are configurable as the project evolves.

### ◈ AI Recommendation Agent

The recommendation engine integrates a locally hosted LLM through Ollama.

**Model:** `llama3.2:3b`

The workflow:

1. Receives resource analysis and verified anomaly findings.
2. Constructs a structured prompt using the available metrics.
3. Sends the prompt to the local LLM.
4. Generates resource observations and optimization recommendations.
5. Returns the results through a FastAPI endpoint.

The AI layer is designed to work with verified findings rather than inventing resource measurements.

**Current capability:** Advisory recommendations. Infrastructure changes are not automatically executed.

---

## ▰ 04. DEPLOYMENT PROTOCOL

`MISSION REQUIREMENTS`

Before launching the system, ensure the following are installed:

- Python 3.12+
- Docker Desktop
- Docker Compose
- Ollama

### Step 1 // Clone Repository

```bash
git clone https://github.com/MedlynJacob/ai-cloud-resource-optimizer.git

cd ai-cloud-resource-optimizer
```

### Step 2 // Configure Local LLM

Install Ollama and pull the model:

```bash
ollama pull llama3.2:3b
```

Start the Ollama service:

```bash
ollama serve
```

Keep Ollama running in a separate terminal.

### Step 3 // Launch Infrastructure

Build and start the Docker services:

```bash
docker compose up -d --build
```

### Step 4 // Verify Deployment

```bash
docker compose ps
```

Check that the services are running.

### Step 5 // Access Command Center

| Service | Address |
|---|---|
| FastAPI | http://localhost:8000 |
| Swagger API Docs | http://localhost:8000/docs |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| cAdvisor | http://localhost:8080 |

---

## ▰ 05. API DATABASE

`AVAILABLE OPERATIONS`

| Endpoint | Function |
|---|---|
| `GET /` | Application information |
| `GET /health` | Health check |
| `GET /api/v1/system/info` | System information |
| `GET /metrics` | Prometheus application metrics |
| `GET /api/v1/resources/report` | Resource analysis report |
| `GET /api/v1/resources/anomalies` | Detected resource anomalies |
| `GET /api/v1/resources/recommendations` | AI-generated recommendations |

Explore the interactive API documentation:

**http://localhost:8000/docs**

---

## ▰ 06. CURRENT SYSTEM LIMITATIONS

Every system has room to evolve.

Current implementation limitations:

- Anomaly detection uses predefined thresholds.
- Recommendations depend on the metrics available from the monitoring pipeline.
- AI recommendations are advisory and require human review.
- Automated scaling and infrastructure modification are not implemented.
- Cloud provisioning and Kubernetes orchestration are planned extensions.

---

## ▰ 07. NEXT MISSIONS

`FUTURE DEVELOPMENT ROADMAP`

- [ ] Adaptive anomaly detection
- [ ] Kubernetes resource monitoring
- [ ] AWS cloud infrastructure integration
- [ ] Terraform-based infrastructure provisioning
- [ ] GitHub Actions CI/CD pipeline
- [ ] Human-approved scaling actions
- [ ] Automated resource optimization workflows
- [ ] Advanced AI-driven resource forecasting

---

## ▰ 08. DEVELOPER PROFILE

<div align="center">

### PLAYER 01 // MEDLYN SAIRAH JACOB

**Computer Science Graduate Student | Software Engineering | AI Systems**

[![GitHub](https://img.shields.io/badge/GitHub-MedlynJacob-181717?style=for-the-badge&logo=github)](https://github.com/MedlynJacob)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/medlynjacob)

</div>

---

<div align="center">

`SYSTEM ONLINE`

**MONITOR. DETECT. ANALYZE. OPTIMIZE.**

*Built with Python, infrastructure monitoring, and a little AI intelligence.*

</div>
