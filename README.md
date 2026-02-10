# Django Microservices + Kafka Example

A simple, GitHub-friendly demo showing microservice communication with **Django + Kafka**.

## What this project includes

- `order_service` (Django REST API)
- `notification_service` (Django REST API)
- `notification_consumer` worker that consumes Kafka events
- Kafka + Zookeeper via Docker Compose
- Automated tests for both services

## Architecture

1. Client sends `POST /api/orders/` to `order_service`.
2. `order_service` saves the order and publishes an `order_created` event to Kafka topic `orders.created`.
3. `notification_consumer` listens to `orders.created` and stores a notification in `notification_service` DB.
4. Client reads notifications from `GET /api/notifications/`.

## Project structure

```text
.
├── docker-compose.yml
├── order_service/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── orders/
└── notification_service/
    ├── Dockerfile
    ├── requirements.txt
    └── notifications/
```

## Quick start

### 1) Build and run

```bash
docker compose up --build
```

Services:
- Order API: `http://localhost:8000`
- Notification API: `http://localhost:8001`
- Kafka broker (host): `localhost:29092`

### 2) Create an order

```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{"product_name": "Mechanical Keyboard", "quantity": 2}'
```

### 3) Read notifications

```bash
curl http://localhost:8001/api/notifications/
```

If consumer is running, you should see an `order_created` notification.

## Run tests

From root:

```bash
docker compose run --rm order_service python manage.py test
docker compose run --rm notification_service python manage.py test
```

## API endpoints

Order service (`localhost:8000`):
- `GET /health/`
- `GET /api/orders/`
- `POST /api/orders/`

Notification service (`localhost:8001`):
- `GET /health/`
- `GET /api/notifications/`

## Notes

- This example uses SQLite for simplicity.
- In production, switch to Postgres, secure secrets, and add retries/observability.
- The consumer command is `python manage.py consume_order_events`.

## Stop everything

```bash
docker compose down
```
