import uuid
from django.db import models
from apps.tasks.models import Task
from apps.users.models import User


class Story(models.Model):
    """
    Story represents comments or system updates on a task.
    """

    id = models.BigAutoField(primary_key=True)

    gid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="stories",
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="stories",
    )

    text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "stories"
        indexes = [
            models.Index(fields=["gid"], name="stories_gid_idx"),
            models.Index(fields=["task"], name="stories_task_idx"),
        ]

    def __str__(self) -> str:
        return f"Story {self.gid}"
