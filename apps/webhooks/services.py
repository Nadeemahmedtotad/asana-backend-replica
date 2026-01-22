import uuid
from django.core.exceptions import ValidationError
from apps.webhooks.models import Webhook


class WebhookService:

    @staticmethod
    def create_webhook(resource_gid: str, target: str) -> Webhook:
        try:
            resource_uuid = uuid.UUID(resource_gid)
        except ValueError:
            raise ValidationError("Invalid resource gid")

        return Webhook.objects.create(
            resource=resource_uuid,
            target=target,
        )

    @staticmethod
    def list_webhooks():
        return Webhook.objects.filter(active=True)

    @staticmethod
    def delete_webhook(webhook_gid: str) -> None:
        try:
            webhook_uuid = uuid.UUID(webhook_gid)
        except ValueError:
            raise ValidationError("Invalid webhook gid")

        Webhook.objects.filter(gid=webhook_uuid).delete()
