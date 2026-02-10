import json
from typing import Any

from django.conf import settings
from kafka import KafkaProducer

from .models import Order


def get_producer() -> KafkaProducer:
    return KafkaProducer(
        bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS.split(","),
        value_serializer=lambda value: json.dumps(value).encode("utf-8"),
        retries=5,
    )


def publish_order_created_event(order: Order) -> None:
    payload: dict[str, Any] = {
        "event_type": "order_created",
        "order_id": order.id,
        "product_name": order.product_name,
        "quantity": order.quantity,
        "created_at": order.created_at.isoformat(),
    }

    producer = get_producer()
    try:
        future = producer.send(settings.KAFKA_ORDER_CREATED_TOPIC, payload)
        future.get(timeout=10)
    finally:
        producer.flush()
        producer.close()
