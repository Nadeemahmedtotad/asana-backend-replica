import uuid


def materialize_path(path_template: str) -> str:
    """
    Converts OpenAPI path templates into usable paths.
    Example:
        /tasks/{task_gid} → /tasks/<uuid>
    """
    path = path_template

    while "{" in path:
        start = path.index("{")
        end = path.index("}")
        path = path[:start] + str(uuid.uuid4()) + path[end + 1 :]

    return path
