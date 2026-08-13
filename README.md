# Agentic AI Marketing Insights Platform

## Overview

FastAPI application that orchestrates local mock LLM agents to analyze multi-channel marketing performance data. It uses SQLAlchemy with PostgreSQL in Docker Compose and a lightweight local agent framework that can be swapped for a real LLM provider later.

## Business Problem

Marketing teams need consistent campaign analysis across ads, web, and CRM signals. The application calculates KPIs, flags anomalies, and records rule-based budget recommendations.

## Constraints and trade-offs

- The agents are deterministic local components, not an evaluated LLM system.
- Recommendations are heuristics and require human review; they do not execute campaign changes.
- SQLite supports local tests, while concurrent workloads require PostgreSQL and operational monitoring.

## Architecture

```mermaid
flowchart LR
  Client[API Client] --> API[FastAPI]
  API --> DB[(PostgreSQL)]
  API --> Planner[CampaignPlannerAgent]
  Planner --> SQLTool[SQL Query Tool]
  SQLTool --> DB
  Planner --> KPI[KPI Calculator]
  KPI --> Anomaly[Anomaly Detection]
  Anomaly --> Insight[InsightGeneratorAgent]
  Insight --> Budget[BudgetOptimizerAgent]
  Budget --> Memory[MemoryAgent]
  Memory --> DB
```

## Tech Stack

Python, FastAPI, SQLAlchemy, PostgreSQL, Docker Compose, pytest, Kubernetes manifests, Helm.

## Features

- `POST /campaigns/ingest` loads ad, web, and CRM metrics.
- `GET /campaigns/{campaign_id}/metrics` returns CTR, conversion rate, CPA, and totals.
- `POST /agents/analyze` runs planner, insight, budget, SQL, KPI, anomaly, and memory steps.
- `GET /agents/insights` returns persisted campaign memory.
- `GET /dashboard` exposes a simple HTML dashboard placeholder.

## Local Setup

```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts/seed.py
uvicorn app.main:app --reload --port 8001
```

The API is available at `http://localhost:8001`. Swagger docs are at `http://localhost:8001/docs`.

## Docker Compose

```bash
docker compose up --build
```

The Compose API port is `8001` and PostgreSQL is exposed on host port `5433`.

## API Usage

```bash
curl -X POST http://localhost:8001/campaigns/ingest \
  -H "Content-Type: application/json" \
  -d '{"records":[{"campaign_id":"spring-launch-2026","channel":"paid_search","segment":"enterprise","event_date":"2026-05-01","impressions":120000,"clicks":7200,"conversions":610,"spend":18200.5,"crm_leads":420}]}'

curl http://localhost:8001/campaigns/spring-launch-2026/metrics
curl -X POST http://localhost:8001/agents/analyze -H "Content-Type: application/json" -d '{"campaign_id":"spring-launch-2026"}'
curl http://localhost:8001/agents/insights
```

## Data Model

- `campaign_metrics`: campaign, channel, segment, date, impressions, clicks, conversions, spend, CRM leads.
- `campaign_insights`: persisted agent memory with summary and recommendation.

## Testing

```bash
python -m pytest -q
```

Tests use a temporary SQLite database and do not require Docker or PostgreSQL.

## Deployment Notes

`deploy/kubernetes` contains plain Kubernetes manifests. `deploy/helm` contains a starter Helm chart. Production tuning would add Redis caching, async ingestion workers, read replicas, and materialized KPI tables.

## Resume Bullet Mapping

- Demonstrates FastAPI orchestration of mock LLM-powered agents over ads and CRM data.
- Shows task planning, tool use, memory, and automated campaign insight generation.
- Includes Docker, Kubernetes, Helm, indexing-oriented models, and performance notes for low-latency production design.

## Future Improvements

- Add a real LLM provider adapter behind `MockLLM`.
- Stream ingestion to a queue for higher event volume.
- Add dashboard screenshots under `screenshots/`.
