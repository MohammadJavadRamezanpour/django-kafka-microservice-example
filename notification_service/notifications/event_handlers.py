from collections.abc import Mapping
from typing import Any

from .models import Notification


REQUIRED_KEYS = {"order_id", "product_name", "quantity"}


def handle_order_created_event(payload: Mapping[str, Any]) -> Notification | None:
    if not REQUIRED_KEYS.issubset(payload.keys()):
        return None

    message = (
        f"Order #{payload['order_id']} created: "
        f"{payload['quantity']} x {payload['product_name']}"
    )
    return Notification.objects.create(
        order_id=int(payload["order_id"]),
        event_type="order_created",
        message=message,
    )
