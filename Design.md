# Design — FastAPI Service Internal Architecture

## Overview

Every FastAPI microservice in this monorepo follows **Neal Ford's Close Architecture** pattern. This document defines the mandatory structure, conventions, and patterns that all services must implement.

## Service Directory Structure

```
<Service-Name>/
|-- pyproject.toml
|-- run_db_mgmt.sh                       # Migrations + start script
|-- main.py                              # FastAPI app entry point
|-- api/
|   |-- __init__.py
|   |-- routes.py                        # FastAPI route definitions
|
|-- facades/
|   |-- __init__.py
|   |-- objects_factory.py               # Singleton: interface → facade impl lookup
|   |-- <aspect>/                        # One folder per business aspect
|       |-- __init__.py
|       |-- interface.py                 # Abstract facade interface
|       |-- impl.py                      # Concrete facade implementation
|       |-- tasks/
|           |-- __init__.py
|           |-- interface.py             # Abstract task interface
|           |-- <task_name>.py           # Concrete task implementation
|
|-- dao/
|   |-- __init__.py
|   |-- objects_factory.py               # Singleton: interface → DAO impl lookup
|   |-- <aspect>/
|       |-- __init__.py
|       |-- interface.py                 # Abstract DAO interface
|       |-- impl.py                      # Concrete DAO implementation
|
|-- common/
|   |-- __init__.py
|   |-- config.py                        # AppConfig (.env reader)
|   |-- logger.py                        # Structured logging
|   |-- constants/
|   |   |-- __init__.py
|   |   |-- runtime_constants.py         # SUCCESS, FAILURE, FATAL_ERROR, SKIP_NEXT_TASK
|   |-- dtos/
|       |-- __init__.py
|       |-- <aspect>_dto.py              # Req, Resp, Ctx classes per aspect
|
|-- db/
|   |-- migrations/
|       |-- V001__<description>.sql      # SQLite migration
|       |-- V001__<description>.pg.sql   # PostgreSQL migration
|
|-- tests/
|   |-- __init__.py
```

## Layer Descriptions

### API Layer (`api/`)
- Defines FastAPI routes (endpoints)
- Performs dependency injection by looking up facades from `FacadeObjectsFactory`
- Constructs `AspectCtx` from the incoming request
- Calls facade methods, inspects the integer return code, and maps to HTTP responses
- **Never contains business logic** — only routing and HTTP mapping

### Facade Layer (`facades/`)
- Implements business workflows as a sequence of tasks
- Each facade method orchestrates one or more tasks in order
- Checks the return code of each task to decide whether to continue, skip, or abort
- **Never accesses the database directly** — delegates to DAO via `DaoObjectsFactory`

### Task Layer (`facades/<aspect>/tasks/`)
- Each task is a single unit of work within a facade workflow
- Tasks implement the `AspectTask` interface with an `execute(ctx) -> int` method
- Tasks may call DAOs for data access
- Tasks modify `ctx.resp` to build up the response
- **Tasks are reusable** — the same task can be used in multiple facade methods

### DAO Layer (`dao/`)
- Data Access Objects handle all database interactions
- Each DAO implements an interface with methods like `find_by_x`, `save`, `delete`
- **Never contains business logic** — only CRUD operations

### Common Layer (`common/`)
- **DTOs** (`dtos/`): Request, Response, and Context classes per aspect
- **Constants** (`constants/`): Integer return codes used across all layers

## Key Patterns

### Context Object (AspectCtx)

Every facade and task receives an `AspectCtx` object as input. This context wraps the request and response:

```python
class AuthCtx:
    def __init__(self, req: AuthReq):
        self.req = req           # Input (immutable after creation)
        self.resp = AuthResp()   # Output (built up by tasks)
```

- `req`: Pydantic model with validated input data
- `resp`: Pydantic model that tasks populate progressively
- The context is passed through the entire call chain: API → Facade → Task → DAO

### Return Code Convention

All facades, tasks, and DAOs return an integer status code:

```python
class RuntimeConstants:
    SUCCESS = 0           # Operation completed successfully
    FAILURE = 1           # Business logic failure (e.g., invalid credentials)
    FATAL_ERROR = 2       # System error (e.g., database unreachable)
    SKIP_NEXT_TASK = 3    # Success, but skip remaining tasks in the workflow
```

The API layer maps these to HTTP status codes:
- `SUCCESS` → 200
- `FAILURE` → 400 or 401 (depending on context)
- `FATAL_ERROR` → 500

### Objects Factory (Singleton)

Each layer has its own `ObjectsFactory` — a singleton class that maps interfaces to implementations:

```python
class FacadeObjectsFactory:
    _instance = None
    _registry: dict = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_registry()
        return cls._instance

    def _init_registry(self):
        self._registry = {
            AuthFacade: AuthFacadeImpl(),
        }

    def lookup(self, interface_cls):
        impl = self._registry.get(interface_cls)
        if impl is None:
            raise ValueError(f"No facade registered for {interface_cls.__name__}")
        return impl
```

- `FacadeObjectsFactory` in `facades/objects_factory.py`
- `DaoObjectsFactory` in `dao/objects_factory.py`
- API layer uses `FacadeObjectsFactory` for dependency injection
- Facades/Tasks use `DaoObjectsFactory` for data access

### Interface + Implementation

All facades, tasks, and DAOs **must** implement an interface (ABC):

```python
# interface.py
from abc import ABC, abstractmethod

class AuthFacade(ABC):
    @abstractmethod
    def login(self, ctx: AuthCtx) -> int:
        pass

# impl.py
class AuthFacadeImpl(AuthFacade):
    def login(self, ctx: AuthCtx) -> int:
        # orchestrate tasks
        ...
```

## Naming Conventions

| Item | Convention | Example |
|------|-----------|---------|
| Python file names | Short, lowercase, no class name matching | `impl.py`, `interface.py`, `validate_creds.py` |
| Aspect folder names | Lowercase, matches business domain | `auth/`, `customer/`, `subscription/` |
| DTO file names | `<aspect>_dto.py` | `auth_dto.py`, `customer_dto.py` |
| Context class | `<Aspect>Ctx` | `AuthCtx`, `CustomerCtx` |
| Request class | `<Aspect>Req` | `AuthReq`, `CustomerReq` |
| Response class | `<Aspect>Resp` | `AuthResp`, `CustomerResp` |
| Facade interface | `<Aspect>Facade` | `AuthFacade`, `CustomerFacade` |
| Facade impl | `<Aspect>FacadeImpl` | `AuthFacadeImpl` |
| Task interface | `<Aspect>Task` | `AuthTask` |
| DAO interface | `<Aspect>Dao` | `AuthDao` |
| DAO impl | `<Aspect>DaoImpl` | `AuthDaoImpl` |

## Call Flow Example

```
POST /auth/login
     │
     ▼
routes.py
  ├── FacadeObjectsFactory.lookup(AuthFacade) → AuthFacadeImpl
  ├── AuthCtx(req=AuthReq(username, password))
  └── auth_facade.login(ctx) → int
           │
           ▼
     AuthFacadeImpl.login(ctx)
       ├── ValidateCredsTask.execute(ctx) → int
       │        └── DaoObjectsFactory.lookup(AuthDao) → AuthDaoImpl
       │             └── auth_dao.find_user_by_username(ctx) → int
       │
       ├── if FAILURE → return FAILURE
       ├── if SKIP_NEXT_TASK → return SUCCESS
       │
       └── GenerateTokenTask.execute(ctx) → int
                └── ctx.resp.access_token = "jwt-..."
                    return SUCCESS
           │
           ▼
routes.py
  ├── result == SUCCESS → return ctx.resp (200)
  ├── result == FAILURE → HTTPException(401)
  └── result == FATAL_ERROR → HTTPException(500)
```

## Adding a New Aspect to an Existing Service

1. Create DTO: `common/dtos/<aspect>_dto.py` with `<Aspect>Req`, `<Aspect>Resp`, `<Aspect>Ctx`
2. Create DAO interface: `dao/<aspect>/interface.py`
3. Create DAO implementation: `dao/<aspect>/impl.py`
4. Register in `dao/objects_factory.py`
5. Create task interface: `facades/<aspect>/tasks/interface.py`
6. Create task implementations: `facades/<aspect>/tasks/<task_name>.py`
7. Create facade interface: `facades/<aspect>/interface.py`
8. Create facade implementation: `facades/<aspect>/impl.py`
9. Register in `facades/objects_factory.py`
10. Add routes in `api/routes.py`

## Adding a New Service

1. Copy the directory structure from Auth-Service as a template
2. Update `pyproject.toml` with service-specific dependencies
3. Replace `auth` aspect with the new service's aspects
4. Each service gets its own `uv` virtual environment (`uv sync`)

## Database Configuration (`.env`)

Each service has a `.env` file (gitignored) and a `.env.example` (committed):

```env
DB_TYPE=sqlite                          # sqlite (default) or postgres
SQLITE_DB_PATH=./data/auth_service.db   # SQLite file location
POSTGRES_HOST=localhost                  # Only used when DB_TYPE=postgres
POSTGRES_PORT=5432
POSTGRES_DB=ecommerce_llm
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
LOG_LEVEL=INFO
```

- By default, all services use **SQLite** for local development — no external dependencies needed
- Set `DB_TYPE=postgres` in `.env` to use the shared PostgreSQL container from `my-local-dev-containers`
- `AppConfig` class in `common/config.py` reads `.env` and exposes `get_db_url()`

## Database Migrations (Alembic)

Each service uses **Alembic** (Python industry-standard migration tool) for all schema creation, table creation, and seed data. `run_db_mgmt.sh` runs `uv run alembic upgrade head` before starting the service.

```
<Service-Name>/
|-- run_db_mgmt.sh                      # Entry point: uv sync + alembic upgrade head + uvicorn
|-- alembic.ini                         # Alembic config (points to alembic/ directory)
|-- alembic/
|   |-- env.py                          # Reads .env, creates schemas, runs migrations
|   |-- script.py.mako                  # Template for new migrations
|   |-- versions/
|       |-- v001_create_xxx_table.py    # Migration: schema + table DDL
|       |-- v002_seed_data.py           # Migration: seed data DML
```

- `alembic/env.py` reads `DB_TYPE` from `.env` — supports both SQLite and PostgreSQL
- For PostgreSQL, `env.py` auto-creates the service schema and any `POSTGRES_SCHEMA_*` schemas from `.env`
- Each service stores its `alembic_version` table in its own schema (e.g., `masterdata.alembic_version`)
- Naming convention: `v<NNN>_<description>.py` (e.g., `v001_create_users_table.py`)
- Migrations include both schema (DDL) and seed data (DML)
- Old `db/migrations/` SQL files are kept for reference but are no longer used

## Structured Logging

Every layer uses `get_logger(name)` from `common/logger.py`:

```python
from common.logger import get_logger

logger = get_logger("facades.auth")

logger.info("AuthFacade.login — start — username=%s", ctx.req.username)
logger.warning("AuthFacade.login — ValidateCredsTask returned %d", result)
```

Naming convention for logger names:

| Layer | Logger Name | Example |
|-------|------------|---------|
| API | `api.routes` | `logger = get_logger("api.routes")` |
| Facade | `facades.<aspect>` | `logger = get_logger("facades.auth")` |
| Task | `tasks.<task_name>` | `logger = get_logger("tasks.validate_creds")` |
| DAO | `dao.<aspect>` | `logger = get_logger("dao.auth")` |
| Main | `main` | `logger = get_logger("main")` |

Log format: `[2024-01-15 10:30:45] INFO [facades.auth] AuthFacade.login — start — username=admin`

Each log line includes: layer, method, action (start/end/error), and relevant context (username, result code).
