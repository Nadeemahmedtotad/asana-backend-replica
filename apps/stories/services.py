import uuid
from typing import List
from django.core.exceptions import ValidationError
from apps.stories.models import Story
from apps.tasks.models import Task
from apps.users.models import User


class StoryService:

    @staticmethod
    def create_story(task_gid: str, user_gid: str, text: str) -> Story:
        try:
            task_uuid = uuid.UUID(task_gid)
            user_uuid = uuid.UUID(user_gid)
        except ValueError:
            raise ValidationError("Invalid gid")

        task = Task.objects.get(gid=task_uuid)
        user = User.objects.get(gid=user_uuid)

        return Story.objects.create(
            task=task,
            created_by=user,
            text=text,
        )

    @staticmethod
    def list_stories(task_gid: str) -> List[Story]:
        try:
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid task gid")

        return list(
            Story.objects.filter(task__gid=task_uuid).order_by("created_at")
        )
