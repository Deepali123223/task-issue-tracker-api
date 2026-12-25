# Task and Issue Tracker API

FastAPI, PostgreSQL, SQLAlchemy, React.js, and Docker Compose stack for issue lifecycle tracking.

## Features
- 4 CRUD endpoints (`GET`, `POST`, `PUT`, `DELETE /issues`) with Pydantic validation.
- 2-service Docker Compose stack (PostgreSQL 16 + FastAPI API).
- React.js client scaffold (`frontend/src/App.jsx`) for local testing.

## Quick Start
```bash
docker compose up --build
