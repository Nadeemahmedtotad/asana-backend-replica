import uuid
from typing import List
from django.core.exceptions import ValidationError
from apps.tags.models import Tag
from apps.workspaces.models import Workspace


class TagService:

    @staticmethod
    def create_tag(workspace_gid: str, name: str) -> Tag:
        try:
            workspace_uuid = uuid.UUID(workspace_gid)
        except ValueError:
            raise ValidationError("Invalid workspace gid")

        workspace = Workspace.objects.get(gid=workspace_uuid)

        return Tag.objects.create(
            name=name,
            workspace=workspace,
        )

    @staticmethod
    def list_tags(workspace_gid: str) -> List[Tag]:
        try:
            workspace_uuid = uuid.UUID(workspace_gid)
        except ValueError:
            raise ValidationError("Invalid workspace gid")

        return list(
            Tag.objects.filter(workspace__gid=workspace_uuid).order_by("name")
        )
