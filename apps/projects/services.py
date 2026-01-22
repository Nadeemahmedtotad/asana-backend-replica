from uuid import UUID

from django.core.exceptions import ValidationError, ObjectDoesNotExist

from .models import Project
from apps.workspaces.models import Workspace
from apps.users.models import User


class ProjectService:
	"""Service layer for Project domain.

	Responsibilities:
	- Validate incoming GIDs using `uuid.UUID`.
	- Perform ORM operations and return model instances.
	- Do not contain any HTTP/DRF logic.
	"""

	@staticmethod
	def create_project(workspace_gid, name, owner_gid=None):
		try:
			workspace_uuid = UUID(str(workspace_gid))
		except Exception:
			raise ValidationError("Invalid workspace_gid format")

		try:
			workspace = Workspace.objects.get(gid=workspace_uuid)
		except Workspace.DoesNotExist:
			raise ObjectDoesNotExist(f"Workspace with gid {workspace_gid} not found")

		owner = None
		if owner_gid is not None:
			try:
				owner_uuid = UUID(str(owner_gid))
			except Exception:
				raise ValidationError("Invalid owner_gid format")

			try:
				owner = User.objects.get(gid=owner_uuid)
			except User.DoesNotExist:
				raise ObjectDoesNotExist(f"User with gid {owner_gid} not found")

		project = Project.objects.create(name=name, workspace=workspace, owner=owner)
		return project

	@staticmethod
	def get_project_by_gid(project_gid):
		try:
			project_uuid = UUID(str(project_gid))
		except Exception:
			raise ValidationError("Invalid project_gid format")

		try:
			return Project.objects.get(gid=project_uuid)
		except Project.DoesNotExist:
			raise ObjectDoesNotExist(f"Project with gid {project_gid} not found")

	@staticmethod
	def list_projects(workspace_gid=None, limit=50):
		try:
			limit_val = int(limit)
		except Exception:
			raise ValidationError("limit must be an integer")

		if limit_val <= 0:
			return []

		qs = Project.objects.all().order_by("id")

		if workspace_gid:
			try:
				workspace_uuid = UUID(str(workspace_gid))
			except Exception:
				raise ValidationError("Invalid workspace_gid format")

			qs = qs.filter(workspace__gid=workspace_uuid)

		return list(qs[:limit_val])

