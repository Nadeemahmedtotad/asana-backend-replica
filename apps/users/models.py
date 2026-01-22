import uuid
from django.db import models


class User(models.Model):
    """
    Internal representation of Asana User
    """

    # Internal PK
    id = models.BigAutoField(primary_key=True)

    # Asana API identifier
    gid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )

    name = models.CharField(max_length=255)
    email = models.EmailField(null=True, blank=True)

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "users"
        indexes = [
            models.Index(fields=["gid"]),
            models.Index(fields=["email"]),
        ]

    def __str__(self):
        return f"{self.name} ({self.gid})"
