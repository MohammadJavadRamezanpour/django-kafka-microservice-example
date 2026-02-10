from django.http import JsonResponse
from django.urls import include, path


def healthcheck(_request):
    return JsonResponse({"status": "ok", "service": "notification-service"})


urlpatterns = [
    path("health/", healthcheck),
    path("api/notifications/", include("notifications.urls")),
]
