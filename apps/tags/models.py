import uuid
from django.db import models
from apps.workspaces.models import Workspace


class Tag(models.Model):
    """
    Tag model for categorizing tasks.
    """

    id = models.BigAutoField(primary_key=True)

    gid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )

    name = models.CharField(max_length=255)

    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name="tags",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "tags"
        indexes = [
            models.Index(fields=["gid"], name="tags_gid_idx"),
            models.Index(fields=["workspace"], name="tags_workspace_idx"),
        ]

    def __str__(self) -> str:
        return self.name
