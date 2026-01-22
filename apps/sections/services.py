import uuid
from typing import List
from django.core.exceptions import ValidationError
from apps.sections.models import Section
from apps.projects.models import Project
from apps.sections.models import TaskSection
from apps.tasks.models import Task



class SectionService:

    @staticmethod
    def create_section(project_gid: str, name: str) -> Section:
        try:
            project_uuid = uuid.UUID(project_gid)
        except ValueError:
            raise ValidationError("Invalid project gid")

        project = Project.objects.get(gid=project_uuid)

        return Section.objects.create(
            name=name,
            project=project,
        )

    @staticmethod
    def list_sections(project_gid: str) -> List[Section]:
        try:
            project_uuid = uuid.UUID(project_gid)
        except ValueError:
            raise ValidationError("Invalid project gid")

        return list(
            Section.objects.filter(project__gid=project_uuid).order_by("created_at")
        )

    @staticmethod
    def add_task_to_section(section_gid: str, task_gid: str) -> None:
        try:
            section_uuid = uuid.UUID(section_gid)
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid gid")

        section = Section.objects.get(gid=section_uuid)
        task = Task.objects.get(gid=task_uuid)

        # Remove existing section association if any
        TaskSection.objects.filter(task=task).delete()

        TaskSection.objects.create(
            task=task,
            section=section,
        )

    @staticmethod
    def remove_task_from_section(section_gid: str, task_gid: str) -> None:
        try:
            section_uuid = uuid.UUID(section_gid)
            task_uuid = uuid.UUID(task_gid)
        except ValueError:
            raise ValidationError("Invalid gid")

        TaskSection.objects.filter(
            section__gid=section_uuid,
            task__gid=task_uuid,
        ).delete()