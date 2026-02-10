from django.db import transaction
from rest_framework import generics
from rest_framework.exceptions import APIException

from .kafka_client import publish_order_created_event
from .models import Order
from .serializers import OrderSerializer


class KafkaUnavailable(APIException):
    status_code = 503
    default_code = "kafka_unavailable"
    default_detail = "Order was not created because Kafka is unavailable."


class OrderListCreateAPIView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    def perform_create(self, serializer: OrderSerializer) -> None:
        with transaction.atomic():
            order = serializer.save()
            try:
                publish_order_created_event(order)
            except Exception as exc:
                raise KafkaUnavailable() from exc
