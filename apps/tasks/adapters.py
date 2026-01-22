from apps.tasks.models import Task


def task_to_compact_dict(task: Task) -> dict:
    return {
        "gid": str(task.gid),
        "name": task.name,
        "resource_type": "task",
    }


def task_to_dict(task: Task) -> dict:
    data = {
        "gid": str(task.gid),
        "name": task.name,
        "completed": task.completed,
        "due_on": task.due_on.isoformat() if task.due_on else None,
        "resource_type": "task",
        "projects": [
            {
                "gid": str(task.project.gid),
                "name": task.project.name,
                "resource_type": "project",
            }
        ],
    }

    if task.assignee:
        data["assignee"] = {
            "gid": str(task.assignee.gid),
            "name": task.assignee.name,
            "resource_type": "user",
        }
    else:
        data["assignee"] = None

    return data
