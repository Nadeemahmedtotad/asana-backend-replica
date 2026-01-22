import uuid
from django.db import models
from apps.projects.models import Project
from apps.users.models import User


class Task(models.Model):
    """
    Core Task model for Asana tasks.
    """

    id = models.BigAutoField(primary_key=True)

    gid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )

    name = models.CharField(max_length=255)
    completed = models.BooleanField(default=False)
    due_on = models.DateField(null=True, blank=True)

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="tasks",
    )

    assignee = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="assigned_tasks",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "tasks"
        indexes = [
            models.Index(fields=["gid"], name="tasks_gid_idx"),
            models.Index(fields=["project"], name="tasks_project_idx"),
            models.Index(fields=["assignee"], name="tasks_assignee_idx"),
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.gid})"


class TaskFollower(models.Model):
    """
    Association between Task and User (followers).
    """

    id = models.BigAutoField(primary_key=True)

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="follower_links",
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="followed_tasks",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "task_followers"
        unique_together = ("task", "user")
        indexes = [
            models.Index(fields=["task"], name="task_followers_task_idx"),
            models.Index(fields=["user"], name="task_followers_user_idx"),
        ]

    def __str__(self):
        return f"{self.user.gid} follows {self.task.gid}"


class TaskDependency(models.Model):
    """
    Directed dependency between tasks.
    task -> depends_on
    """

    id = models.BigAutoField(primary_key=True)

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="dependency_links",
    )

    depends_on = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="dependent_links",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "task_dependencies"
        unique_together = ("task", "depends_on")
        indexes = [
            models.Index(fields=["task"], name="task_dep_task_idx"),
            models.Index(fields=["depends_on"], name="task_dep_depends_on_idx"),
        ]

    def __str__(self):
        return f"{self.task.gid} depends on {self.depends_on.gid}"


from apps.tags.models import Tag


class TaskTag(models.Model):
    """
    Association between Task and Tag.
    """

    id = models.BigAutoField(primary_key=True)

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="tag_links",
    )

    tag = models.ForeignKey(
        Tag,
        on_delete=models.CASCADE,
        related_name="task_links",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "task_tags"
        unique_together = ("task", "tag")
        indexes = [
            models.Index(fields=["task"], name="task_tags_task_idx"),
            models.Index(fields=["tag"], name="task_tags_tag_idx"),
        ]

    def __str__(self):
        return f"{self.task.gid} tagged with {self.tag.gid}"
