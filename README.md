# E-Commerce Operations Brain 🧠

AI-powered multi-agent system for real-time business intelligence, root cause analysis, and human-in-the-loop decision workflows.

## 🎯 Quick Start

### Prerequisites
- **Python 3.12+**
- **Docker & Docker Compose**
- **OpenAI API Key** (for LLM)
- **UV package manager** (or pip)

### Setup (5 minutes)

```bash
# 1. Clone and navigate
cd backend

# 2. Create virtual environment
uv venv
source .venv/bin/activate

# 3. Install dependencies
uv sync

# 4. Create .env file (copy from .env.example)
cp ../.env.example ../.env
# Edit ../.env and add your OPENAI_API_KEY

# 5. Start Docker services
make docker-up

# 6. Run database migrations
make migrate

# 7. Start backend dev server
make dev
```

Backend will be available at: **http://localhost:8000**  
Health check: **http://localhost:8000/health**  
API docs: **http://localhost:8000/docs**

## 📦 Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python 3.12, FastAPI, LangGraph, SQLAlchemy, Pydantic v2 |
| **Database** | PostgreSQL 15, Qdrant (vector search), Temporal (workflows) |
| **Frontend** | Next.js 15, TypeScript, TailwindCSS, Shadcn UI (Phase 8+) |
| **Observability** | Langfuse, LangSmith, Structlog |
| **Testing** | Pytest, React Testing Library, DeepEval |
| **DevOps** | Docker, Docker Compose, Alembic (migrations) |

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                   Next.js Frontend                       │
│        (Chat UI, Dashboard, Approvals, History)         │
└────────────┬────────────────────────────────────────────┘
             │
┌────────────▼────────────────────────────────────────────┐
│                   FastAPI Backend                        │
│  ┌──────────────────────────────────────────────────┐  │
│  │          HTTP Endpoints (routers/)               │  │
│  │  POST /chat, POST /approve, GET /incidents, ...  │  │
│  └─────────┬──────────────────────────────┬─────────┘  │
│            │                              │             │
│  ┌─────────▼──────────────┐    ┌──────────▼─────────┐  │
│  │   LangGraph Agent      │    │    Services Layer   │  │
│  │  ┌─────────────────┐   │    │  (business logic)   │  │
│  │  │ Intent Router   │   │    └─────────────────────┘  │
│  │  │ Supervisor      │   │                             │
│  │  │ Specialists     │   │    ┌─────────────────────┐  │
│  │  │ Memory Agent    │   │    │ Repository Layer    │  │
│  │  │ Reflection      │   │    │ (data access)       │  │
│  │  │ Response Gen    │   │    └────────┬────────────┘  │
│  │  └─────────────────┘   │             │               │
│  └──────────┬──────────────┘             │               │
│             │                           │               │
│             ├──────────────┬────────────┘               │
│             │              │                            │
│  ┌──────────▼──┐   ┌───────▼───────┐  ┌──────────────┐ │
│  │ Tools Layer │   │ Memory Layer  │  │ Workflows    │ │
│  │ (5 tools)   │   │ (Qdrant+PG)   │  │ (Temporal)   │ │
│  └─────────────┘   └───────────────┘  └──────────────┘ │
└──────────────────────────────────────────────────────────┘
             │                    │              │
┌────────────▼───────┐  ┌─────────▼────┐  ┌────▼──────────┐
│  PostgreSQL DB     │  │ Qdrant VectorDB│  │ Temporal     │
│  (incidents,       │  │ (incidents    │  │ (workflows)  │
│   actions, audit)  │  │  embeddings)  │  │              │
└────────────────────┘  └───────────────┘  └─────────────┘
```

## 📂 Folder Structure

```
backend/
├── app/
│   ├── core/              # Config, security, exceptions, dependencies
│   ├── infrastructure/    # DB, Qdrant, Temporal clients
│   ├── models/
│   │   ├── db/           # SQLAlchemy ORM models
│   │   └── schemas/      # Pydantic request/response models
│   ├── repositories/     # Data access layer (CRUD + queries)
│   ├── services/         # Business logic layer
│   ├── routers/          # HTTP endpoints
│   ├── middleware/       # Auth, logging, correlation IDs
│   └── main.py           # FastAPI app entry point
├── agents/               # Multi-agent implementations
├── graphs/               # LangGraph state machine
├── tools/                # Tool implementations (5 business metrics tools)
├── memory/               # Memory strategies (Qdrant + PostgreSQL)
├── workflows/            # Temporal workflows (HITL)
├── observability/        # Langfuse + LangSmith setup
├── tests/
│   ├── unit/            # Unit tests
│   ├── integration/      # Integration tests
│   ├── evaluation/       # DeepEval suite
│   └── fixtures/        # Test fixtures
├── alembic/             # Database migrations
├── scripts/             # Seeding, utilities
├── pyproject.toml       # UV project file + dependencies
└── main.py              # Entry point
```

## 🚀 Development Workflow

### 1. Code Quality (Ruff)

```bash
# Lint
make lint

# Format
make format

# Both
make check
```

### 2. Testing

```bash
# All tests
make test

# With coverage
make test-cov

# Unit tests only
make test-unit

# Integration tests
make test-integration
```

### 3. Docker

```bash
# Build images
make docker-build

# Start all services
make docker-up

# View logs
make docker-logs

# Stop services
make docker-down
```

### 4. Database

```bash
# Run migrations
make migrate

# Seed catalog data (Phase 2+)
make seed
```

## 📋 Project Phases

### Phase 0: Scaffolding ✅
- [x] Folder structure
- [x] Ruff + pre-commit config
- [x] Docker Compose (Postgres, Qdrant, Temporal)
- [x] Pyproject.toml + .python-version
- [x] Makefile + README
- [x] First git commit

### Phase 1: Backend Infrastructure (In Progress)
- [ ] SQLAlchemy models + Alembic migrations
- [ ] Pydantic config (core/config.py)
- [ ] Middleware (auth, logging, correlation IDs)
- [ ] Health check endpoint (/health)
- [ ] Database connection pool

### Phase 2: Tools & Data Access
- [ ] Implement 5 business tools
- [ ] Fake data loader (catalog DB)
- [ ] Repository layer (base CRUD)
- [ ] Integration tests

### Phase 3: Agent Graph Core
- [ ] AgentState TypedDict
- [ ] Intent Router + Supervisor
- [ ] Specialist agents (Sales, Inventory, Marketing, Support)
- [ ] LangGraph compilation

### Phase 4: Memory Layer
- [ ] Qdrant integration
- [ ] Embeddings service
- [ ] Hybrid retrieval
- [ ] Postgres checkpointer

### Phase 5: HITL & Temporal
- [ ] Temporal ApprovalWorkflow
- [ ] HITL node
- [ ] POST /approve endpoint

### Phase 6: API Endpoints
- [ ] POST /chat (streaming)
- [ ] GET /incidents, GET /memory/search
- [ ] Response streaming (NDJSON)

### Phase 7: Observability
- [ ] Langfuse integration
- [ ] LangSmith auto-tracing
- [ ] Custom spans

### Phase 8: Frontend
- [ ] Next.js scaffold
- [ ] ChatWindow component
- [ ] Dashboard, Incidents, Approvals pages

### Phase 9: Evaluation & Testing
- [ ] DeepEval metrics
- [ ] Golden datasets
- [ ] Integration tests

### Phase 10: Production Readiness
- [ ] Multi-stage Docker build
- [ ] Healthchecks
- [ ] Docker Compose verify

## 📖 Documentation

- [Architecture Decision Records](docs/adr/) — Key design choices
- [Agent Design](docs/agent-design.md) — LangGraph graph architecture
- [API Reference](docs/api.md) — Endpoint specifications
- [Deployment](docs/deployment.md) — Production setup

## 🔐 Security

- JWT-based authentication
- Secrets in `.env` (never committed)
- Role-based access control (RBAC)
- Audit logging for all user actions
- Input validation via Pydantic v2

## 🧪 Testing

### Coverage Target: >70% on core agent logic

```bash
make test-cov
# Opens htmlcov/index.html in browser
```

## 🚢 Deployment

### Local Docker

```bash
# Start full stack
make docker-up

# View all services
docker compose ps

# Follow logs
make docker-logs
```

### Docker Service URLs

| Service | URL |
|---------|-----|
| Backend | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| Temporal UI | http://localhost:8080 |
| Qdrant | http://localhost:6333 |
| PostgreSQL | localhost:5432 |

## 📝 Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Required:
- `OPENAI_API_KEY` — for LLM calls
- `SECRET_KEY` — for JWT signing

Optional:
- `LANGFUSE_*_KEY` — for tracing (if enabled)
- `LANGSMITH_API_KEY` — for experiment tracking

## 🤝 Contributing

1. Create feature branch: `git checkout -b feat/my-feature`
2. Code with ruff: `make check`
3. Test: `make test`
4. Commit: `git commit -m "feat: add my feature"`
5. Push & create PR

## 📄 License

MIT

## 🙋 Support

For issues or questions, open a GitHub issue or contact the team.

---

**Built with ❤️ for production-grade AI agents.**
