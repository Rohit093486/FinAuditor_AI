# AI Financial Intelligence Platform

Production-oriented backend scaffold for CoA classification and financial statement generation with:

- FastAPI microservice architecture patterns
- pgvector similarity retrieval on PostgreSQL
- Neo4j ontology constraints
- RAG prompt orchestration
- LLM gateway abstraction (OpenAI/local)
- deterministic rule validation

## Implemented Now

### Full implementation

- CoA Classification Service (end-to-end)
  - `POST /api/v1/classify-ledger`
  - pipeline: embedding -> vector retrieval -> ontology constraints -> Schedule III context -> RAG prompt -> LLM -> rule validation

### Stubs included (service boundaries ready)

- Ingestion Service
- Embedding Service (replace deterministic embedding with provider call)
- Semantic Retrieval Service
- Ontology Service
- Rule Engine Service
- RAG Orchestrator
- CoA Classification Agent
- Output Validation Service
- Financial Statement Generator
- Disclosure Generator Agent
- Feedback Service

## Directory Structure

```text
backend/
  api/
  agents/
  core/
  models/
  repositories/
  services/
  tests/
  Dockerfile
frontend/
  src/
  package.json
  vite.config.ts
```

## Frontend (React + TypeScript)

The `frontend` app includes:

- CoA classification form (`/api/v1/classify-ledger`)
- financial statement generation form (`/api/v1/generate-fs`)
- feedback submission form (`/api/v1/feedback`)
- typed API client and response rendering

Run frontend locally:

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:5173` and proxies `/api` requests to backend `http://localhost:8000`.

## Setup (Local)

1. Create venv and install dependencies:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
```

2. Set env vars (optional defaults already provided in code):

```bash
set APP_POSTGRES_DSN=postgresql+asyncpg://postgres:postgres@localhost:5432/finance
set APP_NEO4J_URI=bolt://localhost:7687
set APP_NEO4J_USER=neo4j
set APP_NEO4J_PASSWORD=password
set APP_LLM_PROVIDER=local
set APP_LOCAL_LLM_URL=http://localhost:11434/api/generate
```

3. Run API:

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

4. Run tests:

```bash
pytest -q
```

## Docker Run

```bash
docker build -t coa-service -f backend/Dockerfile .
docker run --rm -p 8000:8000 coa-service
```

## Local Infra (Compose)

Start local dependencies:

```bash
docker compose up -d
```

Services:

- PostgreSQL + pgvector: `localhost:55432` (db: `finance`)
- Neo4j: `localhost:7687` (user: `neo4j`, password: `password`)
- Redis: `localhost:6379`
- Kafka: `localhost:9092`

For offline local classification without external LLM, run backend with mock gateway:

```bash
set APP_LLM_PROVIDER=mock
set APP_POSTGRES_DSN=postgresql+asyncpg://postgres:postgres@localhost:55432/finance
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8003
```

## API Examples

### 1) Classify Ledger

Request:

```json
{
  "tenant_id": "tenant-acme",
  "ledger_name": "Prepaid Insurance"
}
```

Response (example):

```json
{
  "tenant_id": "tenant-acme",
  "ledger_name": "Prepaid Insurance",
  "result": {
    "category": "Current Asset",
    "confidence": 0.91,
    "explanation": "Prepaid items are expected to be consumed within one operating cycle and align with Schedule III current asset definition.",
    "applied_rules": ["ontology_constraint_check"],
    "retrieved_examples": [
      {
        "ledger_name": "Prepaid Rent",
        "category": "Current Asset",
        "score": 0.887
      }
    ]
  }
}
```

### 2) Generate Financial Statement (stub)

`POST /api/v1/generate-fs`

### 3) Feedback

`POST /api/v1/feedback`

## Notes for Production Hardening

- Replace deterministic embeddings with real embedding provider.
- Add schema migrations (Alembic) and concrete `ledger_embeddings` DDL.
- Add authn/authz and tenant isolation policies at API + DB level.
- Implement Kafka producer/consumer in ingestion and feedback flows.
- Add OpenTelemetry tracing and SLO-based observability.
