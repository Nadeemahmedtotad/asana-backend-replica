from django.core.exceptions import ValidationError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.sections.services import SectionService
from apps.sections.adapters import section_to_dict


class SectionListCreateView(APIView):
    """
    GET /projects/{project_gid}/sections
    POST /projects/{project_gid}/sections
    """

    def get(self, request, project_gid: str):
        try:
            sections = SectionService.list_sections(project_gid)
        except ValidationError:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid project gid",
                            "help": "The provided project GID is invalid",
                        }
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {"data": [section_to_dict(s) for s in sections]},
            status=status.HTTP_200_OK,
        )

    def post(self, request, project_gid: str):
        try:
            name = request.data.get("data", {}).get("name")
            section = SectionService.create_section(project_gid, name)
        except ValidationError as e:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid input",
                            "help": str(e),
                        }
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {"data": section_to_dict(section)},
            status=status.HTTP_201_CREATED,
        )


class SectionAddTaskView(APIView):
    """
    POST /sections/{section_gid}/addTask
    """

    def post(self, request, section_gid: str):
        try:
            task_gid = request.data.get("data", {}).get("task")
            SectionService.add_task_to_section(section_gid, task_gid)
        except ValidationError as e:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid input",
                            "help": str(e),
                        }
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {"data": {}},
            status=status.HTTP_200_OK,
        )

class SectionRemoveTaskView(APIView):
    """
    POST /sections/{section_gid}/removeTask
    """

    def post(self, request, section_gid: str):
        try:
            task_gid = request.data.get("data", {}).get("task")
            SectionService.remove_task_from_section(section_gid, task_gid)
        except ValidationError as e:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid input",
                            "help": str(e),
                        }
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {"data": {}},
            status=status.HTTP_200_OK,
        )
