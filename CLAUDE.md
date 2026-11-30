# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Monorepo for an eCommerce AI platform running entirely on a local NVIDIA RTX 5070 Ti laptop GPU (12 GB VRAM, 32 GB RAM). Covers data ingestion, LLM fine-tuning (QLoRA), agentic AI, FastAPI microservices, and Angular portals — no cloud dependencies.

## Architecture

```
Angular Portals (localhost:4200)
       │ HTTP/REST
       ▼
FastAPI Microservices (ports 8001-8004)
       │
       ├── Facades → Tasks → DAOs (Neal Ford Close Architecture)
       │
       ▼
Shared Infrastructure (separate repo: my-local-dev-containers)
  PostgreSQL │ Redis │ Jaeger │ Prometheus │ Airflow
       │
       ▼
Airflow DAGs → Local GPU (Unsloth/QLoRA/Ollama)
```

**Key architectural decisions:**
- Each FastAPI service follows a strict layered pattern: `api/routes.py` → `facades/` → `facades/<aspect>/tasks/` → `dao/` (see `Design.md` for full details)
- Dependency injection via singleton `ObjectsFactory` classes in each layer (`facades/objects_factory.py`, `dao/objects_factory.py`)
- All facades/tasks/DAOs return integer status codes (`SUCCESS=0`, `FAILURE=1`, `FATAL_ERROR=2`, `SKIP_NEXT_TASK=3`) defined in `common/constants/runtime_constants.py`
- Context objects (`<Aspect>Ctx`) carry request/response through the entire call chain
- Services default to SQLite for local dev; set `DB_TYPE=postgres` in `.env` for PostgreSQL

## Monorepo Layout

- `Middleware/API-Services/Auth-Service/` — Authentication (port 8001)
- `Middleware/API-Services/Customer-Service/` — Customer profiles (port 8002)
- `Middleware/API-Services/MasterData-Service/` — Products, reference data (port 8003)
- `Middleware/API-Services/Workflows-Service/` — Airflow DAG orchestration (port 8004)
- `Middleware/Agents/` — LangChain/CrewAI agents (not yet populated)
- `Middleware/DAGS/Apache-Airflow-DAGS/` — Airflow DAGs (Nike product pipelines, embeddings)
- `Portals/Angular-Apps/admin-portal/` — Angular admin dashboard

## Commands

### Manage All Services (from repo root)

```bash
npm run local:middleware:apis:stop     # stop all 4 FastAPI services
npm run local:middleware:apis:start    # start all 4 FastAPI services
npm run local:middleware:apis:status   # check status

npm run local:portals:all:stop        # stop Angular portal(s)
npm run local:portals:all:start       # start Angular portal(s)
npm run local:portals:all:status      # check status
```

Logs: `.middleware-logs/` and `.portal-logs/`

### FastAPI Service Setup & Run (individual)

```bash
# Set up and start any service (runs migrations then uvicorn with --reload)
cd Middleware/API-Services/<Service-Name>
cp .env.example .env    # first time only
bash run_db_mgmt.sh     # uv sync + migrations + uvicorn start
```

### FastAPI Tests

```bash
cd Middleware/API-Services/<Service-Name>
uv run pytest                       # all tests
uv run pytest tests/test_auth.py    # single file
uv run pytest -k "test_login"       # single test by name
```

### Angular Admin Portal

```bash
cd Portals/Angular-Apps/admin-portal
npm install
npx ng serve            # dev server on localhost:4200
npx ng build            # production build
```

### Shared Infrastructure (from companion repo)

```bash
cd ../my-local-dev-containers
npm run local:containers:all:start    # PostgreSQL, Redis, Jaeger, Prometheus, Airflow
npm run local:containers:all:stop
npm run local:containers:all:status
npm run local:containers:dbs:start    # just DBs
npm run local:containers:airflow:start
```

## Key Conventions

- **`uv` for Python** — each service has its own isolated `.venv` and `uv.lock`. Never use pip. Run `uv sync` to install, `uv run` to execute.
- **Python 3.11+**, Node.js 20+, Angular CLI
- **Database migrations** — Alembic (Python) manages all schema creation, table creation, and seed data. Each service has `alembic/` with `env.py` and versioned migrations in `alembic/versions/`. `run_db_mgmt.sh` runs `uv run alembic upgrade head` before starting the service. Old `db/migrations/` SQL files are kept for reference but are no longer used.
- **Service internal structure** — every service follows the same directory layout: `api/`, `facades/<aspect>/tasks/`, `dao/<aspect>/`, `common/dtos/`, `common/constants/`, `alembic/versions/`. See `Design.md` for the full pattern including naming conventions.
- **Adding a new aspect** — create DTO, DAO interface+impl, task interface+impls, facade interface+impl, register in both ObjectsFactory singletons, add routes.
- **CORS** — services allow `http://localhost:4200` (Angular dev server)
- **GPU constraint** — 12 GB VRAM, use 4-bit quantization (QLoRA) for models > 7B
- **Never commit** `.env` files, model weights, or credentials
