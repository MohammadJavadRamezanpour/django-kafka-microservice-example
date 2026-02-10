from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .event_handlers import handle_order_created_event
from .models import Notification


class NotificationApiTests(APITestCase):
    def setUp(self) -> None:
        self.url = reverse("notification-list")

    def test_list_notifications(self):
        Notification.objects.create(
            order_id=1001,
            event_type="order_created",
            message="Order #1001 created: 1 x Laptop",
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["order_id"], 1001)


class EventHandlerTests(APITestCase):
    def test_handle_order_created_event_creates_notification(self):
        payload = {"order_id": 42, "product_name": "Webcam", "quantity": 3}

        notification = handle_order_created_event(payload)

        self.assertIsNotNone(notification)
        self.assertEqual(Notification.objects.count(), 1)
        self.assertIn("Order #42", notification.message)

    def test_handle_order_created_event_rejects_invalid_payload(self):
        payload = {"order_id": 42}

        notification = handle_order_created_event(payload)

        self.assertIsNone(notification)
        self.assertEqual(Notification.objects.count(), 0)
