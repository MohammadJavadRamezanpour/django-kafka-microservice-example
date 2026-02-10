import json

from django.conf import settings
from kafka import KafkaConsumer


def build_consumer() -> KafkaConsumer:
    return KafkaConsumer(
        settings.KAFKA_ORDER_CREATED_TOPIC,
        bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS.split(","),
        value_deserializer=lambda value: json.loads(value.decode("utf-8")),
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id=settings.KAFKA_CONSUMER_GROUP,
        consumer_timeout_ms=1000,
    )
