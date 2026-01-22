import uuid
from django.db import models


class Webhook(models.Model):
    """
    Webhook registration.
    """

    id = models.BigAutoField(primary_key=True)

    gid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )

    resource = models.UUIDField(
        help_text="GID of the resource being watched",
        db_index=True,
    )

    target = models.URLField(
        help_text="Callback URL",
    )

    active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "webhooks"
        indexes = [
            models.Index(fields=["gid"], name="webhooks_gid_idx"),
            models.Index(fields=["resource"], name="webhooks_resource_idx"),
        ]

    def __str__(self):
        return f"Webhook {self.gid} -> {self.target}"
