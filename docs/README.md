# EventFlow

EventFlow is a real-time event ingestion, processing, and analytics platform designed for scalability, flexibility, and ease of deployment.

---

## Features

* **REST + Kafka ingestion**: Seamlessly capture incoming events across your system.
* **Event normalization**: Standardize events from various vendor formats into a unified structure.
* **Time-series data storage**: Built on PostgreSQL with optional TimescaleDB for optimized performance.
* **Real-time streaming**: Push updates through WebSocket or SSE (Server-Sent Events).
* **Background tasks**: Powered by Celery for tasks such as aggregation and alert evaluation.
* **Rule-based alerting**: Monitor event data with configurable rules and send webhooks when thresholds are met.
* **Data export**: Generate reports and exports in CSV or XLSX formats.
* **Interactive dashboard**: Responsive UI built with React and Vite.
* **Local and production-ready setup**: Orchestrated via Docker Compose.
* **Secure access**: Supports API key and JWT-based authentication.
* **Monitoring metrics**: Exposes Prometheus metrics for observability.

---

## Quickstart Guide

1. **Clone and build the project**

   ```bash
   git clone https://github.com/sukanyaghosh74/EventFlow.git
   cd EventFlow
   make build
   ```

2. **Launch services**

   ```bash
   make up
   ```

3. **Apply database migrations**

   ```bash
   make migrate
   ```

4. **Seed the database**

   ```bash
   make seed
   ```

5. **Run tests**

   ```bash
   make test
   ```

6. **Access the application**

   * Frontend dashboard: `http://localhost:5173`
   * Backend API (Swagger UI): `http://localhost:8000/docs`

7. **Generate simulated events**

   ```bash
   docker-compose run --rm simulator \
     python main.py --n 100 --rate 10 --apikey changeme --url http://backend:8000/v1/events
   ```

8. **Run worker for asynchronous processing**

   ```bash
   docker-compose run --rm worker
   ```

---

## API Examples

* **Ingest an event**

  ```bash
  curl -X POST http://localhost:8000/v1/events \
    -H "X-EVENTFLOW-APIKEY: changeme" \
    -H "Content-Type: application/json" \
    -d '{
      "ts": 1680000000,
      "t_id": "a-1",
      "type": "click",
      "props": {
        "user": "alice"
      }
    }'
  ```

* **Fetch event rate**

  ```bash
  curl "http://localhost:8000/v1/reports/event-rate?start=2023-01-01T00:00:00&end=2099-12-31T23:59:59"
  ```

* **Export events**

  ```bash
  curl -OJ "http://localhost:8000/v1/reports/export?format=csv&start=2023-01-01T00:00:00&end=2099-12-31T23:59:59"
  ```

* **User authentication (dashboard)**

  ```bash
  curl -X POST http://localhost:8000/v1/auth/login \
    -d '{"username":"admin","password":"admin"}' \
    -H "Content-Type: application/json"
  ```

---

## Configuration: Environment Variables

For flexibility across environments, configuration is managed using environment variables. Reference the `.env.example` file for required settings.

---

## Deployment & Observability

* Build production-ready containers:

  ```bash
  make build
  ```

* Deploy services in detached mode:

  ```bash
  docker-compose -f docker-compose.yml up -d
  ```

* Monitor real-time metrics via:

  ```
  http://localhost:8001
  ```

  (Prometheus-compatible endpoint; you can optionally extend the stack with Grafana.)

---

## Additional Notes

* **Optional Time‑series enhancements**: TimescaleDB is recommended for high-performance time-series queries but not mandatory.
* **Local development fallback**: SQLite can be used for lightweight testing and development workflows—configured via the test suite’s `conftest.py`.

---

## Why EventFlow?

EventFlow delivers a comprehensive, end-to-end solution for event-driven systems. It simplifies ingestion and normalization, supports real-time delivery, background processing, alerting, and monitoring—all in a Dockerized, extensible package.

---

## Contributing

Contributions are welcome. Please clone the repository, submit pull requests, or file issues. Whether it’s new features, bug fixes, or enhancements, your input helps improve EventFlow.

---

## License & Acknowledgements

Distributed under the MIT License. See the `LICENSE` file for full terms.
