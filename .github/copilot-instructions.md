# Copilot Instructions for risk-ai Codebase

## Overview
This repository implements a modular risk analysis and eventization system for telemetry data, using RAG (Retrieval-Augmented Generation) and LLMs. The architecture is designed for extensibility, clear separation of concerns, and easy integration with external data sources and models.

## Architecture & Major Components
- **configs/**: YAML configs for global settings, rules, and logging. These drive model selection, thresholds, and eventization logic.
- **data/**: Example datasets for offline replay and demo purposes.
- **prompts/**: System and style prompts for LLM tasks (judgement, explanation, few-shot examples).
- **schemas/**: JSON Schemas for incident and evidence outputs, used for validation and strict output formatting.
- **app/**: Main Python package, split into:
  - **orchestrator/**: Main pipeline and risk scoring logic. Entry point for chaining modules.
  - **ingest/**: Data loaders (Kafka, DB, file) and windowing utilities.
  - **eventization/**: Rule/statistics-based evidence detection and event text templating.
  - **rag/**: Vector DB management (FAISS/PGVector), hybrid retrieval, and document chunking.
  - **llm/**: Unified model client, judgement, and explanation modules.
  - **api/**: FastAPI service exposing /judge, /explain, /report endpoints. Pydantic models for input/output.
  - **storage/**: Persistence (PSQL/Redis/ES) and caching utilities.
  - **utils/**: Timezone, window, logging, and schema validation helpers.
- **scripts/**: CLI scripts for index building, backtesting, and demo runs.
- **tests/**: Pytest-based tests for core modules, with fixtures for sample data.
- **docker/**: Dockerfile and Compose for API and supporting services (pgvector, redis, faiss-server).
- **ci/**: GitHub Actions for linting, testing, and schema validation.

## Developer Workflows
- **Build & Run**: Use the `Makefile` for common tasks (`make run`, `make dev`, `make test`, `make lint`, `make docker`).
- **Config Hot-Reload**: Update YAMLs in `configs/` for live changes to rules and logging.
- **Testing**: Run `pytest tests/` for unit/integration tests. Fixtures in `tests/fixtures.py`.
- **API**: Start FastAPI via `app/api/main.py`. Endpoints: `/judge`, `/explain`, `/report`.
- **Backtest**: Use `scripts/backtest.py` for historical evaluation.
- **RAG Index**: Build/update via `scripts/build_index.py`.

## Project-Specific Patterns
- **Eventization**: Convert telemetry numbers to text using context-aware templates (`app/eventization/templates.py`).
- **Strict Output**: All LLM outputs must conform to JSON Schema (`schemas/incident.schema.json`).
- **Hybrid Retrieval**: RAG combines vector search and keyword/asset_id filtering (`app/rag/retriever.py`).
- **Unified Model Client**: All LLM calls go through `app/llm/client.py` for easy model switching.
- **Hot-Reloadable Rules**: Eventization rules in `configs/rules.yaml` can be updated without redeploy.

## Integration Points
- **External DBs**: Ingest and storage modules support Kafka, PSQL, Redis, ES.
- **Vector DB**: FAISS/PGVector for RAG.
- **LLMs**: Supports Claude, GPT, vLLM, Ollama via unified client.
- **API**: FastAPI for service endpoints.

## Conventions
- Use YAML for configs, JSON for schemas.
- All new modules should include docstrings and comments explaining their role.
- Follow existing directory structure for new features.
- Use `Makefile` for all routine tasks.

## Example Workflow
1. Ingest telemetry data via `app/ingest/loaders.py`.
2. Apply eventization rules (`app/eventization/detector.py`), convert to text (`templates.py`).
3. Embed and index evidence (`app/rag/index.py`).
4. Retrieve context (`retriever.py`), call LLM (`llm/client.py`).
5. Validate output against schema (`schemas/incident.schema.json`).
6. Serve/report via API (`app/api/main.py`).

---
For unclear or missing conventions, please ask for clarification or provide feedback to improve these instructions.
