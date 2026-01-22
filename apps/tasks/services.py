import uuid
from typing import List, Optional
from django.core.exceptions import ValidationError
from apps.tasks.models import Task
from apps.projects.models import Project
from apps.users.models import User
from apps.tasks.models import TaskFollower
from apps.tasks.models import TaskDependency
from apps.tasks.models import TaskTag
from apps.tags.models import Tag




class TaskService:

    @staticmethod
    def create_task(
        project_gid: str,
        name: str,
        assignee_gid: Optional[str] = None,
        due_on: Optional[str] = None,
    ) -> Task:

        try:
            project_uuid = uuid.UUID(project_gid)
        except ValueError:
            raise ValidationError("Invalid project gid")

        project = Project.objects.get(gid=project_uuid)

        assignee = None
        if assignee_gid:
            try:
                assignee_uuid = uuid.UUID(assignee_gid)
            except ValueError:
                raise ValidationError("Invalid assignee gid")

            assignee = User.objects.get(gid=assignee_uuid)

        return Task.objects.create(
            name=name,
            project=project,
            assignee=assignee,
            due_on=due_on,
        )

    @staticmethod
    def get_task_by_gid(task_gid: str) -> Task:
        try:
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid task gid")

        return Task.objects.get(gid=task_uuid)

    @staticmethod
    def list_tasks(
        project_gid: Optional[str] = None,
        assignee_gid: Optional[str] = None,
        limit: int = 50,
    ) -> List[Task]:

        qs = Task.objects.all().order_by("id")

        if project_gid:
            qs = qs.filter(project__gid=project_gid)

        if assignee_gid:
            qs = qs.filter(assignee__gid=assignee_gid)

        return list(qs[:limit])

    @staticmethod
    def add_followers(task_gid: str, follower_gids: list[str]) -> None:
        try:
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid task gid")

        task = Task.objects.get(gid=task_uuid)

        for gid in follower_gids:
            try:
                user_uuid = uuid.UUID(gid)
            except ValueError:
                raise ValidationError("Invalid follower gid")

            user = User.objects.get(gid=user_uuid)

            TaskFollower.objects.get_or_create(
                task=task,
                user=user,
            )

    @staticmethod
    def remove_followers(task_gid: str, follower_gids: list[str]) -> None:
        try:
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid task gid")

        TaskFollower.objects.filter(
            task__gid=task_uuid,
            user__gid__in=follower_gids,
        ).delete()

    @staticmethod
    def list_followers(task_gid: str) -> list[User]:
        try:
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid task gid")

        return list(
            User.objects.filter(
                followed_tasks__task__gid=task_uuid
            ).distinct()
        )

    @staticmethod
    def add_dependencies(task_gid: str, dependency_gids: list[str]) -> None:
        try:
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid task gid")

        task = Task.objects.get(gid=task_uuid)

        for gid in dependency_gids:
            try:
                dep_uuid = uuid.UUID(gid)
            except ValueError:
                raise ValidationError("Invalid dependency gid")

            if str(task.gid) == gid:
                raise ValidationError("Task cannot depend on itself")

            depends_on = Task.objects.get(gid=dep_uuid)

            TaskDependency.objects.get_or_create(
                task=task,
                depends_on=depends_on,
            )

    @staticmethod
    def remove_dependencies(task_gid: str, dependency_gids: list[str]) -> None:
        try:
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid task gid")

        TaskDependency.objects.filter(
            task__gid=task_uuid,
            depends_on__gid__in=dependency_gids,
        ).delete()

    @staticmethod
    def list_dependencies(task_gid: str) -> list[Task]:
        try:
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid task gid")

        return list(
            Task.objects.filter(
                dependent_links__task__gid=task_uuid
            ).distinct()
        )
    

    @staticmethod
    def add_tag(task_gid: str, tag_gid: str) -> None:
        try:
            task_uuid = uuid.UUID(task_gid)
            tag_uuid = uuid.UUID(tag_gid)
        except ValueError:
            raise ValidationError("Invalid gid")

        task = Task.objects.get(gid=task_uuid)
        tag = Tag.objects.get(gid=tag_uuid)

        TaskTag.objects.get_or_create(
            task=task,
            tag=tag,
        )

    @staticmethod
    def remove_tag(task_gid: str, tag_gid: str) -> None:
        try:
            task_uuid = uuid.UUID(task_gid)
            tag_uuid = uuid.UUID(tag_gid)
        except ValueError:
            raise ValidationError("Invalid gid")

        TaskTag.objects.filter(
            task__gid=task_uuid,
            tag__gid=tag_uuid,
        ).delete()

    @staticmethod
    def list_tags(task_gid: str) -> list[Tag]:
        try:
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid task gid")

        return list(
            Tag.objects.filter(
                task_links__task__gid=task_uuid
            ).distinct()
        )