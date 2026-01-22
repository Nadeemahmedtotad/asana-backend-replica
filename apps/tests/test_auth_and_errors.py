import pytest
from django.test import Client


@pytest.mark.django_db
def test_missing_auth_header():
    client = Client()

    response = client.get("/tasks")

    assert response.status_code == 401
    assert response.json()["errors"][0]["message"] == "Authentication required"
