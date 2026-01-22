from django.apps import apps
from django.core.exceptions import ImproperlyConfigured


TAG_MODEL_MAP = {
    "tasks": "tasks.Task",
    "projects": "projects.Project",
    "users": "users.User",
    "workspaces": "workspaces.Workspace",
    "tags": "tags.Tag",
    "stories": "stories.Story",
    "sections": "sections.Section",
    "custom_fields": "custom_fields.CustomField",
    # extend incrementally
}


def get_model_for_operation(operation):
    """
    Resolve Django model using OpenAPI tag.
    """
    if not operation.tags:
        raise ImproperlyConfigured("Operation has no tags")

    tag = operation.tags[0]

    if tag not in TAG_MODEL_MAP:
        raise ImproperlyConfigured(f"No model mapping for tag: {tag}")

    app_label, model_name = TAG_MODEL_MAP[tag].split(".")
    return apps.get_model(app_label, model_name)


from rest_framework.response import Response
from rest_framework import status

from apps.openapi.crud.selectors import list_objects, get_object_by_gid
from apps.openapi.crud.serializers import get_serializer_for_model


def handle_read(operation, request, path_params):
    model = get_model_for_operation(operation)

    # Detail endpoint
    if path_params:
        obj = get_object_by_gid(model, list(path_params.values())[0])
        serializer = get_serializer_for_model(model)(obj)
        return Response({"data": serializer.data}, status=status.HTTP_200_OK)

    # Collection endpoint
    qs = list_objects(model, request.query_params)
    serializer = get_serializer_for_model(model, many=True)(qs)
    return Response({"data": serializer.data}, status=status.HTTP_200_OK)
