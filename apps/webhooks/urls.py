from django.urls import path
from apps.webhooks.views import WebhookListCreateView, WebhookDeleteView

urlpatterns = [
    path("webhooks", WebhookListCreateView.as_view()),
    path("webhooks/<str:webhook_gid>", WebhookDeleteView.as_view()),
]
