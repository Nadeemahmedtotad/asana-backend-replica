import uuid
import pytest
from django.test import Client

from apps.workspaces.models import Workspace
from apps.projects.models import Project
from apps.tasks.models import Task


@pytest.mark.django_db
def test_create_and_list_tasks_flow():
    client = Client()
    user_gid = str(uuid.uuid4())

    workspace = Workspace.objects.create(
        name="Test Workspace"
    )

    project = Project.objects.create(
        name="Test Project",
        workspace=workspace,
    )

    task = Task.objects.create(
        name="Test Task",
        project=project,   # ✅ correct
    )

    response = client.get(
        "/tasks",
        HTTP_X_USER_GID=user_gid,
    )

    assert response.status_code == 200
    data = response.json()["data"]

    assert any(t["gid"] == str(task.gid) for t in data)
