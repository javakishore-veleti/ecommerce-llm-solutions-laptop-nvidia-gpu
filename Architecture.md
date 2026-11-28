# Architecture

## Overview

This platform follows a **monorepo microservices architecture** where each FastAPI service is independently deployable, with shared infrastructure containers managed externally via `my-local-dev-containers`.

## High-Level Architecture

```
                    ┌──────────────────────────────────────┐
                    │          Portals (Angular)            │
                    │     Admin Dashboard / Customer Chat   │
                    └──────────────┬───────────────────────┘
                                   │ HTTP
                    ┌──────────────▼───────────────────────┐
                    │         API Gateway / Routes          │
                    └──┬───────────┬───────────┬───────────┘
                       │           │           │
              ┌────────▼──┐ ┌─────▼─────┐ ┌───▼──────────┐
              │Auth-Service│ │Customer-  │ │Workflows-    │
              │  (FastAPI) │ │Service    │ │Service       │
              │            │ │(FastAPI)  │ │(FastAPI)     │
              └─────┬──────┘ └─────┬─────┘ └──────┬──────┘
                    │              │               │
              ┌─────▼──────────────▼───────────────▼──────┐
              │              Shared Infrastructure         │
              │  PostgreSQL │ Redis │ Jaeger │ Prometheus  │
              └────────────────────────────────────────────┘
                                   │
              ┌────────────────────▼───────────────────────┐
              │              Agents (LangChain)            │
              │  Support │ Recommend │ Review │ Marketing  │
              └────────────────────┬───────────────────────┘
                                   │
              ┌────────────────────▼───────────────────────┐
              │         Apache Airflow (DAGs)              │
              │  Data Ingestion │ Fine-Tuning │ Inference  │
              └────────────────────┬───────────────────────┘
                                   │
              ┌────────────────────▼───────────────────────┐
              │        Local NVIDIA GPU (RTX 5070 Ti)      │
              │   Ollama │ Unsloth │ QLoRA │ llama.cpp     │
              └───────────────────────────────────────────-┘
```

## Layer Responsibilities

### Portals (Angular)
- User-facing web applications
- Admin dashboards for model management and monitoring
- Customer-facing AI chat interface
- Communicates exclusively via REST APIs

### API Services (FastAPI)
- Independent microservices, each with its own `uv` virtual environment
- Follow Neal Ford's Close Architecture pattern (see Design.md)
- Stateless — all state lives in PostgreSQL or Redis
- Each service owns its own database schema

### Agents (LangChain / CrewAI)
- Autonomous AI systems that use tools to accomplish tasks
- Powered by fine-tuned local LLMs via Ollama
- Each agent has access to specific tools (DB, APIs, vector search)
- Agents are invoked by API services or Airflow DAGs

### DAGs (Apache Airflow)
- Orchestrate long-running and GPU-intensive tasks
- Data ingestion, cleaning, and preparation pipelines
- LLM fine-tuning jobs (QLoRA on local GPU)
- Model evaluation and benchmarking
- Batch inference jobs

### Shared Infrastructure
- Managed by `my-local-dev-containers` repo
- PostgreSQL, Redis, Jaeger, Prometheus, ELK Stack, Airflow
- All containers grouped under single Docker Desktop project
- npm scripts for start/stop/status

## Communication Patterns

| From | To | Method |
|------|-----|--------|
| Portal | API Service | REST (HTTP) |
| API Service | API Service | REST (HTTP) |
| API Service | Agent | Direct Python call |
| API Service | Database | SQLAlchemy (PostgreSQL) |
| API Service | Cache | Redis client |
| Workflows-Service | Airflow | Airflow REST API |
| Airflow DAG | GPU | PyTorch / Unsloth / Ollama |
| Agent | Vector DB | ChromaDB client |
| All Services | Jaeger | OpenTelemetry (traces) |
| All Services | Prometheus | Metrics endpoint |
| All Services | ELK | Structured logging |

## Data Flow

```
External Data Sources (APIs, datasets)
         │
         ▼
  Airflow DAG: Data Ingestion
         │
         ▼
  Airflow DAG: Data Cleaning & Preparation
         │
         ▼
  Airflow DAG: LLM Fine-Tuning (GPU)
         │
         ▼
  Ollama: Serve Fine-Tuned Model
         │
         ▼
  Agent: Uses Model + Tools
         │
         ▼
  API Service: Exposes to Portal
         │
         ▼
  Portal: User Interaction
```

## Deployment Topology (Local)

All services run locally on the Lenovo Legion Pro 7:

| Component | Runtime |
|-----------|---------|
| FastAPI services | `uvicorn` (direct or via Docker) |
| Angular apps | `ng serve` (dev) |
| Infrastructure | Docker Compose (via `my-local-dev-containers`) |
| LLM inference | Ollama (native) |
| LLM training | Python + PyTorch + CUDA (WSL2) |
| DAG orchestration | Airflow (Docker) |
