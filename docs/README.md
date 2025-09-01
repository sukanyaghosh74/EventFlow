# EventFlow

EventFlow is a real-time event ingestion, processing, and analytics platform.

## Features

- REST + Kafka event ingestion
- Event normalization for multiple vendor shapes
- PostgreSQL/TimescaleDB storage
- Real-time WebSocket/SSE streaming
- Celery background jobs (aggregates, alerting)
- Rule-based alerting with webhook support
- Reporting and export endpoints (CSV/XLSX)
- React + Vite dashboard
- Docker Compose for local/prod
- API key and JWT auth
- Prometheus metrics endpoint

## Quickstart

### 1. Clone and build

```sh
git clone https://github.com/sukanyaghosh74/eventflow.git
cd eventflow
make build
```

### 2. Start all services

```sh
make up
```

### 3. Apply migrations

```sh
make migrate
```

### 4. Seed DB

```sh
make seed
```

### 5. Run tests

```sh
make test
```

### 6. Access dashboard

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000/docs

### 7. Simulate events

```sh
docker-compose run --rm simulator python main.py --n 100 --rate 10 --apikey changeme --url http://backend:8000/v1/events
```

### 8. Run worker

```sh
docker-compose run --rm worker
```

## API Examples

#### Ingest event

```sh
curl -X POST http://localhost:8000/v1/events \
  -H "X-EVENTFLOW-APIKEY: changeme" \
  -H "Content-Type: application/json" \
  -d '{"ts": 1680000000, "t_id": "a-1", "type": "click", "props": {"user": "alice"}}'
```

#### Get event rate

```sh
curl "http://localhost:8000/v1/reports/event-rate?start=2023-01-01T00:00:00&end=2099-12-31T23:59:59"
```

#### Export events

```sh
curl -OJ "http://localhost:8000/v1/reports/export?format=csv&start=2023-01-01T00:00:00&end=2099-12-31T23:59:59"
```

#### Auth (dashboard)

```sh
curl -X POST http://localhost:8000/v1/auth/login -d '{"username":"admin","password":"admin"}' -H "Content-Type: application/json"
```

## Environment Variables

See `.env.example` for all variables.

## Production

- Build images: `make build`
- Set env vars (see `.env.example`)
- Use `docker-compose -f docker-compose.yml up -d`

## Observability

- Prometheus metrics: http://localhost:8001
- (Optional) Add Grafana and Prometheus to docker-compose for dashboards.

## Notes

- For time-series features, TimescaleDB is recommended but not strictly required.
- For local dev, SQLite fallback is possible for most features (see conftest.py).
