from django.shortcuts import render
from apps.tasks.models import Task
# Create your views here.
from django.core.exceptions import ValidationError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.tasks.services import TaskService
from apps.tasks.adapters import task_to_dict, task_to_compact_dict
from apps.users.adapters import user_to_compact_dict



class TaskListCreateView(APIView):
    """
    GET /tasks
    POST /tasks
    """

    def get(self, request):
        if not request.headers.get("X-User-GID"):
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

        tasks = TaskService.list_tasks(
            project_gid=request.query_params.get("project"),
            assignee_gid=request.query_params.get("assignee"),
            limit=int(request.query_params.get("limit", 50)),
        )

        return Response(
            {
                "data": [task_to_compact_dict(t) for t in tasks],
                "next_page": None,
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        try:
            data = request.data.get("data", {})
            task = TaskService.create_task(
                project_gid=data.get("project"),
                name=data.get("name"),
                assignee_gid=data.get("assignee"),
                due_on=data.get("due_on"),
            )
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
            {"data": task_to_dict(task)},
            status=status.HTTP_201_CREATED,
        )


class TaskDetailView(APIView):
    """
    GET /tasks/{task_gid}
    """

    def get(self, request, task_gid: str):
        try:
            task = TaskService.get_task_by_gid(task_gid)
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
        except Task.DoesNotExist:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Task not found",
                            "help": "The task with the given gid does not exist",
                        }
                    ]
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(
            {"data": task_to_dict(task)},
            status=status.HTTP_200_OK,
        )


class TaskAddFollowersView(APIView):
    """
    POST /tasks/{task_gid}/addFollowers
    """

    def post(self, request, task_gid: str):
        try:
            follower_gids = request.data.get("data", {}).get("followers", [])
            TaskService.add_followers(task_gid, follower_gids)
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

        return Response({"data": {}}, status=status.HTTP_200_OK)


class TaskRemoveFollowersView(APIView):
    """
    POST /tasks/{task_gid}/removeFollowers
    """

    def post(self, request, task_gid: str):
        try:
            follower_gids = request.data.get("data", {}).get("followers", [])
            TaskService.remove_followers(task_gid, follower_gids)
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

        return Response({"data": {}}, status=status.HTTP_200_OK)


class TaskFollowersListView(APIView):
    """
    GET /tasks/{task_gid}/followers
    """

    def get(self, request, task_gid: str):
        try:
            users = TaskService.list_followers(task_gid)
        except ValidationError as e:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid task gid",
                            "help": str(e),
                        }
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "data": [user_to_compact_dict(u) for u in users],
            },
            status=status.HTTP_200_OK,
        )
    
class TaskAddDependenciesView(APIView):
    """
    POST /tasks/{task_gid}/addDependencies
    """

    def post(self, request, task_gid: str):
        try:
            dependency_gids = request.data.get("data", {}).get("dependencies", [])
            TaskService.add_dependencies(task_gid, dependency_gids)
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

        return Response({"data": {}}, status=status.HTTP_200_OK)



class TaskRemoveDependenciesView(APIView):
    """
    POST /tasks/{task_gid}/removeDependencies
    """

    def post(self, request, task_gid: str):
        try:
            dependency_gids = request.data.get("data", {}).get("dependencies", [])
            TaskService.remove_dependencies(task_gid, dependency_gids)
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

        return Response({"data": {}}, status=status.HTTP_200_OK)


class TaskDependenciesListView(APIView):
    """
    GET /tasks/{task_gid}/dependencies
    """

    def get(self, request, task_gid: str):
        try:
            tasks = TaskService.list_dependencies(task_gid)
        except ValidationError as e:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid task gid",
                            "help": str(e),
                        }
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "data": [
                    {
                        "gid": str(t.gid),
                        "name": t.name,
                        "resource_type": "task",
                    }
                    for t in tasks
                ]
            },
            status=status.HTTP_200_OK,
        )


class TaskAddTagView(APIView):
    """
    POST /tasks/{task_gid}/addTag
    """

    def post(self, request, task_gid: str):
        try:
            tag_gid = request.data.get("data", {}).get("tag")
            TaskService.add_tag(task_gid, tag_gid)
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

        return Response({"data": {}}, status=status.HTTP_200_OK)


class TaskRemoveTagView(APIView):
    """
    POST /tasks/{task_gid}/removeTag
    """

    def post(self, request, task_gid: str):
        try:
            tag_gid = request.data.get("data", {}).get("tag")
            TaskService.remove_tag(task_gid, tag_gid)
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

        return Response({"data": {}}, status=status.HTTP_200_OK)


class TaskTagsListView(APIView):
    """
    GET /tasks/{task_gid}/tags
    """

    def get(self, request, task_gid: str):
        try:
            tags = TaskService.list_tags(task_gid)
        except ValidationError as e:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid task gid",
                            "help": str(e),
                        }
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "data": [
                    {
                        "gid": str(t.gid),
                        "name": t.name,
                        "resource_type": "tag",
                    }
                    for t in tags
                ]
            },
            status=status.HTTP_200_OK,
        )
