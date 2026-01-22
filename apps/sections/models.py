import uuid
from django.db import models
from apps.projects.models import Project


class Section(models.Model):
    """
    Section groups tasks within a project.
    """

    id = models.BigAutoField(primary_key=True)

    gid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )

    name = models.CharField(max_length=255)

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="sections",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "sections"
        indexes = [
            models.Index(fields=["gid"], name="sections_gid_idx"),
            models.Index(fields=["project"], name="sections_project_idx"),
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.gid})"


from apps.tasks.models import Task


class TaskSection(models.Model):
    """
    Association between Task and Section.
    A task can belong to only one section per project.
    """

    id = models.BigAutoField(primary_key=True)

    task = models.OneToOneField(
        Task,
        on_delete=models.CASCADE,
        related_name="section_membership",
    )

    section = models.ForeignKey(
        Section,
        on_delete=models.CASCADE,
        related_name="task_memberships",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "task_sections"
        unique_together = ("task", "section")

    def __str__(self):
        return f"{self.task.gid} -> {self.section.gid}"
