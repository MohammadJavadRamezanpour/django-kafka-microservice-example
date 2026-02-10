from unittest.mock import patch

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Order


class OrderApiTests(APITestCase):
    def setUp(self) -> None:
        self.url = reverse("order-list-create")

    @patch("orders.views.publish_order_created_event")
    def test_create_order_publishes_kafka_event(self, mock_publish):
        payload = {"product_name": "Mechanical Keyboard", "quantity": 2}

        response = self.client.post(self.url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)
        mock_publish.assert_called_once()

    @patch("orders.views.publish_order_created_event", side_effect=Exception("Kafka unavailable"))
    def test_create_order_rolls_back_when_kafka_fails(self, _mock_publish):
        payload = {"product_name": "Mouse", "quantity": 1}

        response = self.client.post(self.url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_503_SERVICE_UNAVAILABLE)
        self.assertEqual(Order.objects.count(), 0)

    def test_list_orders(self):
        Order.objects.create(product_name="Laptop", quantity=1)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["product_name"], "Laptop")
