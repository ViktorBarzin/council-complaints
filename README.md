# Council Complaints

`Council Complaints` is a mobile-first civic reporting app that reduces borough reporting friction by using hardcoded, researched council playbooks instead of asking residents to understand local bureaucracy themselves.

The first release targets `Islington` and covers environmental and street issues such as litter, fly-tipping, graffiti, potholes, and street-light faults. Reports are `private by default`, use `camera-only` evidence capture, and are blocked when anti-spam checks fail.

## Stack

- `FastAPI` backend
- `SvelteKit` frontend
- `PostgreSQL` primary datastore
- `Docker` for local development and cluster deployment

## Local Development

```bash
cp .env.example .env
docker compose up --build
```

App: `http://localhost:8000`

API health: `http://localhost:8000/api/health`

## Initial Scope

- Hardcoded Islington playbook
- Camera-only reporting policy enforced in API
- Address normalization placeholder
- Spam assessment for duplicate content, location mismatch, stale capture, and high submission velocity
- Resident-facing report intake and admin visibility pages

## Project Layout

```text
backend/   FastAPI application, playbooks, spam logic, data models
frontend/  SvelteKit static frontend served by FastAPI
.github/   GitHub Actions build and deploy trigger
.woodpecker/ Woodpecker rollout pipeline
```
