# eCommerce LLM Solutions — Laptop NVIDIA GPU

**End-to-end eCommerce AI platform built and run entirely on a personal laptop with an NVIDIA RTX 5070 Ti GPU.**

Fine-tune open-weight LLMs, build agentic AI systems, and serve eCommerce intelligence — all locally, no cloud required.

---

## Overall Objective

Build a production-grade, modular eCommerce AI platform that runs on consumer hardware (Lenovo Legion Pro 7, NVIDIA RTX 5070 Ti, 12 GB VRAM, 32 GB RAM). The platform covers the full lifecycle:

1. **Data Ingestion** — Collect and manage eCommerce data (products, reviews, support tickets, subscriptions) via Apache Airflow DAGs
2. **LLM Fine-Tuning** — Fine-tune 7B-8B parameter models (Llama 3, Mistral, Qwen) using QLoRA on the local GPU
3. **LLM Inference** — Run fine-tuned models locally via Ollama for real-time eCommerce tasks
4. **Agentic AI** — Autonomous agents that use tools (search, DB, APIs) to handle customer support, recommendations, and more
5. **API Services** — FastAPI microservices exposing AI capabilities to frontends and external systems
6. **Portals** — Angular web applications for admin dashboards, customer-facing AI features, and monitoring

---

## Monorepo Structure

```
ecommerce-llm-solutions-laptop-nvidia-gpu/
|
|-- .github/
|   |-- workflows/                    # GitHub Actions (manually triggered)
|
|-- Middleware/
|   |-- API-Services/
|   |   |-- Auth-Service/             # FastAPI - Authentication & authorization
|   |   |-- Customer-Service/         # FastAPI - Customer profiles, segments, subscriptions
|   |   |-- MasterData-Service/       # FastAPI - Products, subscriptions, country mappings
|   |   |-- Workflows-Service/        # FastAPI - Orchestrates Airflow DAGs and other workflows
|   |
|   |-- Agents/                       # Agentic AI systems (LangChain, CrewAI)
|   |                                 # - Customer support agent
|   |                                 # - Product recommendation agent
|   |                                 # - Review analysis agent
|   |                                 # - Marketing copy agent
|   |
|   |-- DAGS/
|       |-- Apache-Airflow-DAGS/      # Airflow DAGs for:
|                                     # - Data ingestion & downloads
|                                     # - Data cleaning & preparation
|                                     # - LLM fine-tuning jobs (QLoRA on local GPU)
|                                     # - LLM training from scratch (small models)
|                                     # - Model evaluation & benchmarking
|                                     # - Running local LLM inference
|
|-- Portals/
|   |-- Angular-Apps/                 # Angular web applications
|                                     # - Admin dashboard
|                                     # - Customer-facing AI chat
|                                     # - Model management UI
|
|-- Docs/                             # Architecture docs, API specs, guides
|
|-- README.md
|-- CLAUDE.md
|-- LICENSE
|-- .gitignore
```

---

## Sub-Projects

### Middleware / API-Services

Each service is an **independent FastAPI microservice** with its own `uv` virtual environment, `pyproject.toml`, tests, and Dockerfile. We use **`uv`** (not pip) for Python dependency management to prevent cross-service dependency conflicts and for faster installs.

```
Middleware/API-Services/Auth-Service/
|-- pyproject.toml          # Service-specific dependencies
|-- uv.lock                 # Locked dependency versions
|-- .venv/                  # Isolated uv virtual environment
|-- src/
|-- tests/
|-- Dockerfile
```

| Service | Port | Purpose | Key Endpoints |
|---------|------|---------|---------------|
| **Auth-Service** | 8001 | JWT-based authentication, user management | `/auth/login`, `/auth/register` |
| **Customer-Service** | 8002 | Customer profiles, subscriptions, segments | `/customers`, `/customers/{id}` |
| **MasterData-Service** | 8003 | Products, subscriptions, app endpoints, reference data | `/products`, `/subscriptions`, `/app-end-point-defs` |
| **Workflows-Service** | 8004 | Trigger and monitor Airflow DAGs, WF execution logs | `/wf-exec-log`, `/airflow/dags`, `/airflow/sync` |

### Middleware / Agents

Agentic AI systems powered by fine-tuned local LLMs:

| Agent | Purpose | Tools It Uses |
|-------|---------|---------------|
| **Customer Support Agent** | Handle support tickets, returns, product questions | Product DB, Order API, Knowledge Base |
| **Product Recommendation Agent** | Personalized recommendations from natural language queries | Vector DB (ChromaDB), Product Catalog |
| **Review Analysis Agent** | Summarize reviews, extract sentiment, flag issues | Review DB, Analytics API |
| **Marketing Copy Agent** | Generate product descriptions, email campaigns, SMS copy | Product Catalog, Brand Guidelines |
| **Subscription Churn Agent** | Identify at-risk subscribers, generate retention offers | Customer DB, Subscription API |

### Middleware / DAGS (Apache Airflow)

DAGs orchestrate GPU-intensive and data pipeline tasks:

| DAG Category | What It Does |
|-------------|-------------|
| **Data Ingestion** | Download datasets from APIs (Best Buy, Walmart, Hugging Face), scrape product data |
| **Data Management** | Clean, anonymize, deduplicate, and format data into instruction-tuning pairs |
| **LLM Fine-Tuning** | Run QLoRA fine-tuning jobs on the local NVIDIA GPU using Unsloth |
| **LLM Training** | Train small transformer models from scratch (educational / experimental) |
| **Model Evaluation** | Benchmark fine-tuned models against test sets, track metrics |
| **Local Inference** | Load models into Ollama, run batch inference jobs |

### Portals / Angular-Apps

Web-based interfaces for interacting with the platform.

### Docs

Architecture decision records, API specifications, setup guides, and runbooks.

### .github/workflows

GitHub Actions with **manual trigger** (`workflow_dispatch`) for:
- Running tests across all microservices
- Building Docker images
- Linting and code quality checks
- Documentation generation

---

## Local Infrastructure (Shared Containers)

This project uses shared Docker containers from the companion repo:

**[my-local-dev-containers](https://github.com/javakishore-veleti/my-local-dev-containers)**

| Container | Purpose | Used By |
|-----------|---------|---------|
| **PostgreSQL** | Persistent storage for customers, products, orders, subscriptions | Auth-Service, Customer-Service |
| **Redis** | Caching, session management, rate limiting | Auth-Service, API-Services |
| **Jaeger** | Distributed tracing across microservices | All API-Services |
| **Prometheus** | Metrics collection and monitoring | All services |
| **Apache Airflow** | DAG orchestration for data pipelines and LLM training jobs | DAGS |

Start all shared containers:
```bash
cd ../my-local-dev-containers
npm run local:containers:all:start
```

---

## Hardware

| Component | Spec |
|-----------|------|
| **Laptop** | Lenovo Legion Pro 7 16IAX10H |
| **CPU** | Intel Core Ultra 7 255HX (20 cores) |
| **GPU** | NVIDIA GeForce RTX 5070 Ti Laptop (12 GB VRAM) |
| **RAM** | 32 GB DDR5 |
| **CUDA** | 13.2 |
| **OS** | Windows 11 Pro + WSL2 |

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **LLM Base Models** | Llama 3.1 8B, Mistral 7B, Qwen 2.5 7B |
| **Fine-Tuning** | Unsloth, QLoRA, PEFT, TRL |
| **Local Inference** | Ollama, llama.cpp |
| **Agent Framework** | LangChain, CrewAI |
| **Python Package Manager** | uv (isolated venv per microservice) |
| **API Services** | FastAPI (Python) |
| **Workflow Orchestration** | Apache Airflow |
| **Frontend** | Angular |
| **DB Migrations** | Alembic (Python) |
| **Vector Database** | ChromaDB, PgVector |
| **Database** | PostgreSQL (per-service schemas) |
| **Cache** | Redis |
| **Observability** | Jaeger (tracing), Prometheus (metrics) |
| **Containers** | Docker, Docker Compose |
| **CI/CD** | GitHub Actions (manual triggers) |

---

## Getting Started

### Prerequisites

- Windows 11 with WSL2 installed
- Docker Desktop
- Node.js 20+ and Angular CLI
- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (Python package manager)
- NVIDIA drivers + CUDA toolkit
- Ollama installed

### Quick Start

```bash
# 1. Clone both repos into your preferred directory
git clone https://github.com/javakishore-veleti/ecommerce-llm-solutions-laptop-nvidia-gpu.git
git clone https://github.com/javakishore-veleti/my-local-dev-containers.git

# 2. Start shared infrastructure (creates ~/runtime_data/datasets + starts all containers)
cd my-local-dev-containers
bash docker-all-up.sh

# 3. Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 4. Set up and run each FastAPI service (each has its own isolated environment)
cd ecommerce-llm-solutions-laptop-nvidia-gpu/Middleware/API-Services/Auth-Service
cp .env.example .env        # Edit .env to switch DB_TYPE to postgres if needed
uv sync                     # Install dependencies
bash run_db_mgmt.sh         # Run DB migrations then start the service

# 5. Install Ollama and pull a base model
ollama pull llama3.1:8b
```

---

## Default Credentials (Local Dev)

| Service | Username | Password |
|---------|----------|----------|
| **Auth-Service** | `admin` | `admin123` |
| **Auth-Service** | `testuser` | `test123` |
| **PostgreSQL** | `postgres` | `postgres` |
| **Redis** | — | No password |
| **Airflow** | `admin` | `admin` |

Each FastAPI service defaults to **SQLite** for local development. To use PostgreSQL instead, set `DB_TYPE=postgres` in the service's `.env` file.

---

## Blog Post

For a detailed walkthrough of the approach, use cases, data requirements, and what works vs. what doesn't, read the full blog post:

[Kishore Veleti's Personal Laptop — Building LLMs for eCommerce Business](https://productcognizant.com/my-kishore-veletis-personal-gpu-laptop-for-ai-research-lenovo-legion-pro-7-with-nvidia-rtx-5070-ti-building-llms-for-ecommerce-business-my-experiences/)

---

## License

This project is licensed under the terms of the [LICENSE](LICENSE) file.
