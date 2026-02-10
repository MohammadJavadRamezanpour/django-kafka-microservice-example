from django.urls import include, path
from django.http import JsonResponse


def healthcheck(_request):
    return JsonResponse({"status": "ok", "service": "order-service"})


urlpatterns = [
    path("health/", healthcheck),
    path("api/orders/", include("orders.urls")),
]
