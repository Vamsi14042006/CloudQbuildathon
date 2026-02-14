# Infrastructure Audit and Compliance Monitoring Pipeline

This repository contains a deployable frontend and backend for infrastructure audit and compliance monitoring.

## Architecture

- **Backend**: FastAPI service providing audit findings and SOC2 control status.
- **Frontend**: Static dashboard (HTML/CSS/JS) that visualizes audit and compliance data.
- **Pipeline**: GitHub Actions workflow that runs backend tests and Trivy security scanning.

## Local Deployment

### Option 1: Docker Compose

```bash
docker compose up --build
```

Services:
- Frontend: http://localhost:8080
- Backend API docs: http://localhost:8000/docs

### Option 2: Run without Docker

Backend:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Frontend:
```bash
cd frontend
python -m http.server 8080
```

## API Endpoints

- `GET /health`
- `GET /api/audits`
- `GET /api/compliance/status`

## Compliance Pipeline

GitHub Actions file: `.github/workflows/infrastructure-audit-compliance.yml`

- Runs `pytest` against the backend.
- Runs Trivy to fail on HIGH/CRITICAL findings.
