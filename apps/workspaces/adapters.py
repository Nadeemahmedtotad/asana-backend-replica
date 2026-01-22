from typing import Dict, Any


def workspace_to_dict(workspace) -> Dict[str, Any]:
    """Convert a Workspace model instance to an Asana-compatible dict.

    - Converts `gid` (UUID) to string
    - Includes `resource_type` (falls back to literal "workspace" if empty)
    - Does NOT expose internal PK fields
    """

    gid = getattr(workspace, "gid", None)
    name = getattr(workspace, "name", None)
    resource_type = getattr(workspace, "resource_type", None) or "workspace"

    return {
        "gid": str(gid) if gid is not None else None,
        "name": name,
        "resource_type": resource_type,
    }


def workspace_to_response(workspace) -> Dict[str, Any]:
    """Alias for `workspace_to_dict` for clarity when returning full responses."""

    return workspace_to_dict(workspace)
