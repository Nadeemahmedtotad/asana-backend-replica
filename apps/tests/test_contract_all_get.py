import uuid
import pytest
from django.test import Client

from apps.openapi.registry import APIRegistry
from apps.openapi.validators.schema import validate_response
from apps.tests.utils import materialize_path


@pytest.mark.django_db
def test_all_get_endpoints_contract():
    client = Client()
    user_gid = str(uuid.uuid4())

    for op in APIRegistry.all():
        if op.method != "get":
            continue

        path = materialize_path(op.path)

        response = client.get(
            path,
            HTTP_X_USER_GID=user_gid,
        )

        if response.status_code == 200:
            validate_response(op.response_schema, response.json())
