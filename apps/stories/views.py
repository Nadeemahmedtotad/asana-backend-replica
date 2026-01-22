from django.core.exceptions import ValidationError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.stories.services import StoryService
from apps.stories.adapters import story_to_dict


class StoryListCreateView(APIView):
    """
    GET /tasks/{task_gid}/stories
    POST /tasks/{task_gid}/stories
    """

    def get(self, request, task_gid: str):
        try:
            stories = StoryService.list_stories(task_gid)
        except ValidationError:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid task gid",
                            "help": "The provided task GID is invalid",
                        }
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "data": [story_to_dict(s) for s in stories],
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request, task_gid: str):
        user_gid = request.headers.get("X-User-GID")
        if not user_gid:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Authentication required",
                            "help": "Provide X-User-GID header",
                        }
                    ]
                },
                status=status.HTTP_401_UNAUTHORIZED,
            )

        try:
            text = request.data.get("data", {}).get("text")
            story = StoryService.create_story(task_gid, user_gid, text)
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
            {"data": story_to_dict(story)},
            status=status.HTTP_201_CREATED,
        )
