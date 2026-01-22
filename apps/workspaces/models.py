from django.db import models
import uuid


class Workspace(models.Model):
	"""Core Workspace model for Asana workspaces.

	Stores only core fields (internal PK, external UUID gid, name, resource_type)
	along with timestamps. Indexes are added on `gid` for lookups.
	"""

	id = models.BigAutoField(primary_key=True)
	gid = models.UUIDField(
        default=uuid.uuid4,   # ✅ REQUIRED
        unique=True,
        editable=False,
        db_index=True,
    )
	name = models.CharField(max_length=255)
	resource_type = models.CharField(max_length=50, blank=True)

	created_at = models.DateTimeField(auto_now_add=True)
	modified_at = models.DateTimeField(auto_now=True)

	class Meta:
		db_table = "workspaces"
		indexes = [models.Index(fields=["gid"], name="workspaces_gid_idx")]

	def __str__(self) -> str:  # pragma: no cover - trivial
		return f"{self.name} ({self.gid})"
