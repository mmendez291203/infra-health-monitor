# Infrastructure Health Monitor

A lightweight HTTP service that exposes real-time system metrics (CPU, memory, disk, network) via a REST API. Containerized with Docker and deployed through a GitHub Actions CI/CD pipeline.

## Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /health` | Service health check |
| `GET /metrics` | Live system metrics (JSON) |

## Run locally

```bash
# With Python
pip install -r requirements.txt
python app.py

# With Docker
docker build -t infra-health-monitor .
docker run -p 8080:8080 infra-health-monitor

# With Docker Compose
docker compose up
```

Then open: http://localhost:8080/metrics

## Run tests

```bash
pytest tests/ -v
```

## CI/CD Pipeline

Every push to `main` triggers a GitHub Actions workflow that:

1. **Tests** — runs pytest on all test cases
2. **Builds** — builds the Docker image
3. **Pushes** — publishes to GitHub Container Registry (GHCR)

```yaml
on: push → test → build → push to ghcr.io
```

## Pull from GHCR

```bash
docker pull ghcr.io/mariomendezzu/infra-health-monitor:latest
docker run -p 8080:8080 ghcr.io/mariomendezzu/infra-health-monitor:latest
```

## Tech stack

- Python 3.12 · Flask · psutil
- Docker · Docker Compose
- GitHub Actions · GitHub Container Registry (GHCR)
