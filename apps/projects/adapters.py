from typing import Dict, Any


def project_to_dict(project) -> Dict[str, Any]:
    """Convert a Project model instance to an Asana-compatible dict.

    - Converts UUID fields to strings
    - Includes `resource_type`: "project"
    - Does not expose internal PKs
    """

    gid = getattr(project, "gid", None)
    name = getattr(project, "name", None)
    workspace = getattr(project, "workspace", None)
    owner = getattr(project, "owner", None)
    created_at = getattr(project, "created_at", None)
    modified_at = getattr(project, "modified_at", None)

    return {
        "gid": str(gid) if gid is not None else None,
        "name": name,
        "workspace": str(getattr(workspace, "gid", None)) if workspace is not None else None,
        "owner": str(getattr(owner, "gid", None)) if owner is not None else None,
        "resource_type": "project",
        "created_at": created_at.isoformat() if created_at is not None else None,
        "modified_at": modified_at.isoformat() if modified_at is not None else None,
    }


def project_to_response(project) -> Dict[str, Any]:
    """Alias for clarity when returning full response objects."""

    return project_to_dict(project)
