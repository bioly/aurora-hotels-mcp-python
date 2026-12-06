
# Aurora Hotels MCP — Python

A hands-on learning project covering modern Python,
REST API development, backend engineering and MCP.

## Technology stack

- Python 3.14
- Python virtual environment (.venv)
- FastAPI
- Uvicorn
- Pydantic
- pytest
- HTTPX
- Ruff
- Pyright
- Visual Studio Code

## Local development

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -e ".[dev]"

## Run the application

    python -m aurora_hotels

Development mode with automatic reload:

    python -m uvicorn aurora_hotels.main:app \
        --reload --port 8080

## Application endpoints

- Health: http://127.0.0.1:8080/health
- Swagger: http://127.0.0.1:8080/docs
- ReDoc: http://127.0.0.1:8080/redoc
- OpenAPI: http://127.0.0.1:8080/openapi.json

## Automated tests

    python -m pytest

## Code quality

    ruff check .
    ruff format --check .
    pyright

## Architecture

- api: REST endpoints and DTOs
- domain: Business entities and rules
- application: Services and repository contracts
- infrastructure: Persistence and external APIs
- mcp_server: MCP integration

## Learning roadmap

- [x] Phase 1: Project scaffold and FastAPI server
- [ ] Phase 2: Hotel domain model
- [ ] Phase 3: Repository and application service
- [ ] Phase 4: Hotel REST API
- [ ] Phase 5: DTOs and validation
- [ ] Phase 6: Dependency injection and configuration
- [ ] Phase 7: Rooms, availability and rates
- [ ] Phase 8: Asynchronous Python
- [ ] Phase 9: Database persistence
- [ ] Phase 10: REST API quality and security
- [ ] Phase 11: MCP fundamentals
- [ ] Phase 12: First MCP server
- [ ] Phase 13: Hotel MCP tools
- [ ] Phase 14: MCP over Streamable HTTP
- [ ] Phase 15: AI assistant integration
- [ ] Phase 16: Production readiness
- [ ] Phase 17: Docker and CI/CD
- [ ] Phase 18: Architecture and performance review
