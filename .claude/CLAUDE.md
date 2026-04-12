# Council Complaints — Project Knowledge

## Overview

Mobile-first civic reporting app for borough issue reporting. The first production target is `Islington`.

## Architecture

- `backend/`: FastAPI API and static-file host
- `frontend/`: SvelteKit static frontend
- `Dockerfile`: multi-stage build that bakes frontend assets into the backend image

## Product Rules

- Reports are private by default
- Evidence is camera-only
- Council routing is hardcoded and versioned per council
- `Islington` is the initial council playbook
- Anti-spam should block suspicious reports by default

## Local Run

```bash
cp .env.example .env
docker compose up --build
```
