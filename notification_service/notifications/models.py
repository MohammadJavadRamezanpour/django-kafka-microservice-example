from django.db import models


class Notification(models.Model):
    order_id = models.PositiveIntegerField(db_index=True)
    event_type = models.CharField(max_length=100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Notification<{self.id}> order={self.order_id}"
