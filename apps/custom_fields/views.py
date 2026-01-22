from django.shortcuts import render

# Create your views here.
from django.core.exceptions import ValidationError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.custom_fields.services import CustomFieldService
from apps.custom_fields.adapters import (
    custom_field_to_dict,
    task_custom_field_value_to_dict,
)


class CustomFieldListCreateView(APIView):
    """
    GET /custom_fields
    POST /custom_fields
    """

    def get(self, request):
        workspace_gid = request.query_params.get("workspace")
        fields = CustomFieldService.list_custom_fields(workspace_gid)
        return Response({"data": [custom_field_to_dict(cf) for cf in fields]})

    def post(self, request):
        try:
            data = request.data.get("data", {})
            cf = CustomFieldService.create_custom_field(
                workspace_gid=data.get("workspace"),
                name=data.get("name"),
                field_type=data.get("type"),
            )
        except ValidationError as e:
            return Response(
                {"errors": [{"message": "Invalid input", "help": str(e)}]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response({"data": custom_field_to_dict(cf)}, status=status.HTTP_201_CREATED)

class TaskCustomFieldListView(APIView):
    """
    GET /tasks/{task_gid}/custom_fields
    """

    def get(self, request, task_gid: str):
        values = CustomFieldService.list_task_custom_fields(task_gid)
        return Response(
            {"data": [task_custom_field_value_to_dict(v) for v in values]}
        )


class TaskCustomFieldSetView(APIView):
    """
    POST /tasks/{task_gid}/custom_fields/{custom_field_gid}
    """

    def post(self, request, task_gid: str, custom_field_gid: str):
        try:
            CustomFieldService.set_task_custom_field_value(
                task_gid,
                custom_field_gid,
                request.data.get("data", {}),
            )
        except ValidationError as e:
            return Response(
                {"errors": [{"message": "Invalid input", "help": str(e)}]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response({"data": {}}, status=status.HTTP_200_OK)
