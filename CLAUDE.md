# CLAUDE.md

## Project Overview

This is a monorepo for an eCommerce AI platform that runs entirely on a local NVIDIA RTX 5070 Ti laptop GPU (12 GB VRAM, 32 GB RAM). It covers data ingestion, LLM fine-tuning, agentic AI, API services, and web portals.

## Monorepo Layout

- `Middleware/API-Services/` — Independent FastAPI microservices (Auth, Customer, Workflows)
- `Middleware/Agents/` — Agentic AI systems using LangChain/CrewAI with local fine-tuned LLMs
- `Middleware/DAGS/Apache-Airflow-DAGS/` — Airflow DAGs for data pipelines, LLM fine-tuning, inference
- `Portals/Angular-Apps/` — Angular frontend applications
- `Docs/` — Architecture docs, API specs, guides
- `.github/workflows/` — GitHub Actions with manual triggers (workflow_dispatch)

## Key Conventions

- Each FastAPI service under `Middleware/API-Services/` is an independent microservice with its own `uv` virtual environment, `pyproject.toml`, `uv.lock`, tests, and Dockerfile
- Use `uv` (not pip) for all Python dependency management — each service has its own isolated `.venv` to prevent dependency conflicts
- To set up a service: `cd Middleware/API-Services/<service-name> && uv sync`
- Python version: 3.11+
- FastAPI services use PostgreSQL (shared container) and Redis (shared container)
- Shared Docker containers (Postgres, Redis, Jaeger, Prometheus) live in a separate repo: `my-local-dev-containers`
- LLM fine-tuning uses Unsloth + QLoRA on the local GPU
- Local inference via Ollama
- Angular apps use Node.js 20+

## Commands

- Start all shared containers: `cd ../my-local-dev-containers && npm run local:containers:all:start`
- Stop all shared containers: `cd ../my-local-dev-containers && npm run local:containers:all:stop`
- Container status: `cd ../my-local-dev-containers && npm run local:containers:all:status`
- Start only DBs: `cd ../my-local-dev-containers && npm run local:containers:dbs:start`
- Start only Airflow: `cd ../my-local-dev-containers && npm run local:containers:airflow:start`

## Important Notes

- All LLM training/inference runs on the local NVIDIA GPU — no cloud dependencies
- GPU VRAM limit is 12 GB — use 4-bit quantization (QLoRA) for models > 7B
- Always anonymize customer data before using in training pipelines
- Never commit `.env` files, model weights, or credentials
