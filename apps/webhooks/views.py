from django.shortcuts import render

# Create your views here.
from django.core.exceptions import ValidationError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.webhooks.services import WebhookService
from apps.webhooks.models import Webhook


class WebhookListCreateView(APIView):
    """
    GET /webhooks
    POST /webhooks
    """

    def get(self, request):
        webhooks = WebhookService.list_webhooks()
        return Response(
            {
                "data": [
                    {
                        "gid": str(w.gid),
                        "resource": str(w.resource),
                        "target": w.target,
                        "active": w.active,
                        "resource_type": "webhook",
                    }
                    for w in webhooks
                ]
            }
        )

    def post(self, request):
        # Asana handshake
        handshake = request.headers.get("X-Hook-Secret")
        if handshake:
            response = Response(status=status.HTTP_200_OK)
            response["X-Hook-Secret"] = handshake
            return response

        try:
            data = request.data.get("data", {})
            webhook = WebhookService.create_webhook(
                resource_gid=data.get("resource"),
                target=data.get("target"),
            )
        except ValidationError as e:
            return Response(
                {"errors": [{"message": "Invalid input", "help": str(e)}]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "data": {
                    "gid": str(webhook.gid),
                    "resource": str(webhook.resource),
                    "target": webhook.target,
                    "active": webhook.active,
                    "resource_type": "webhook",
                }
            },
            status=status.HTTP_201_CREATED,
        )


class WebhookDeleteView(APIView):
    """
    DELETE /webhooks/{webhook_gid}
    """

    def delete(self, request, webhook_gid: str):
        try:
            WebhookService.delete_webhook(webhook_gid)
        except ValidationError as e:
            return Response(
                {"errors": [{"message": "Invalid webhook gid", "help": str(e)}]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(status=status.HTTP_204_NO_CONTENT)
