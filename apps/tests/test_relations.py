import uuid
import pytest
from django.test import Client

from apps.workspaces.models import Workspace
from apps.projects.models import Project
from apps.tasks.models import Task, TaskTag
from apps.tags.models import Tag


@pytest.mark.django_db
def test_task_tag_association():
    client = Client()
    user_gid = str(uuid.uuid4())

    workspace = Workspace.objects.create(name="WS")
    project = Project.objects.create(name="Project", workspace=workspace)

    task = Task.objects.create(name="Task", project=project)
    tag = Tag.objects.create(name="Urgent", workspace=workspace)

    TaskTag.objects.create(task=task, tag=tag)

    # ✅ Correct Asana-style access
    response = client.get(
        f"/tasks/{task.gid}/tags",
        HTTP_X_USER_GID=user_gid,
    )

    assert response.status_code == 200
    data = response.json()["data"]

    assert any(t["gid"] == str(tag.gid) for t in data)
