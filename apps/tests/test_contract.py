import uuid
from django.test import Client
import pytest

from apps.openapi.registry import APIRegistry
from apps.openapi.validators.schema import validate_response


@pytest.mark.django_db
def test_tasks_contract():
    client = Client()
    user_gid = str(uuid.uuid4())

    response = client.get(
        "/tasks",
        HTTP_X_USER_GID=user_gid,
    )

    assert response.status_code == 200

    operation = APIRegistry.match("get", "/tasks")
    validate_response(operation.response_schema, response.json())
