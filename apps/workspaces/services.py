import uuid
from typing import List

from django.core.exceptions import ValidationError

from apps.workspaces.models import Workspace


class WorkspaceService:
    @staticmethod
    def get_workspace_by_gid(gid: str) -> Workspace:
        try:
            gid_uuid = uuid.UUID(gid)
        except (ValueError, TypeError):
            raise ValidationError("Invalid workspace gid")

        return Workspace.objects.get(gid=gid_uuid)

    @staticmethod
    def list_workspaces_for_user(user) -> List[Workspace]:
        """Return a list of Workspace instances for the given user.

        Attempts to use common related names (`workspaces`, `workspace_set`) if
        present on the user instance; otherwise returns an empty list. This
        keeps the service free of assumptions about the membership model.
        """

        # Prefer explicit related manager if available
        if hasattr(user, "workspaces"):
            try:
                return list(user.workspaces.all())
            except Exception:
                return []

        if hasattr(user, "workspace_set"):
            try:
                return list(user.workspace_set.all())
            except Exception:
                return []

        # No relation detected; return empty list to avoid guessing business logic
        return []
