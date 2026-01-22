from django.core.exceptions import ValidationError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.tags.services import TagService
from apps.tags.adapters import tag_to_dict


class TagListCreateView(APIView):
    """
    GET /workspaces/{workspace_gid}/tags
    POST /workspaces/{workspace_gid}/tags
    """

    def get(self, request, workspace_gid: str):
        try:
            tags = TagService.list_tags(workspace_gid)
        except ValidationError:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid workspace gid",
                            "help": "The provided workspace GID is invalid",
                        }
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {"data": [tag_to_dict(t) for t in tags]},
            status=status.HTTP_200_OK,
        )

    def post(self, request, workspace_gid: str):
        try:
            name = request.data.get("data", {}).get("name")
            tag = TagService.create_tag(workspace_gid, name)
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
            {"data": tag_to_dict(tag)},
            status=status.HTTP_201_CREATED,
        )
