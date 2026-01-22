import uuid

from django.db import models

from apps.workspaces.models import Workspace
from apps.users.models import User


class Project(models.Model):
	"""Core Project model for Asana projects.

	- Internal PK: BigAutoField
	- External gid: UUIDField (Asana gid)
	- Belongs to a Workspace; optional owner (User)
	- Timestamps for creation and modification
	"""

	id = models.BigAutoField(primary_key=True)
	gid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, db_index=True)
	name = models.CharField(max_length=255)

	workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name="projects")
	owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="owned_projects")

	created_at = models.DateTimeField(auto_now_add=True)
	modified_at = models.DateTimeField(auto_now=True)

	class Meta:
		db_table = "projects"
		indexes = [
			models.Index(fields=["gid"], name="projects_gid_idx"),
			models.Index(fields=["workspace"], name="projects_workspace_idx"),
		]

	def __str__(self):
		return f"{self.name} ({self.gid})"

