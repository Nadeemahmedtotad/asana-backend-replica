from django.core.exceptions import ValidationError, ObjectDoesNotExist

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.users.services import UserService
from apps.projects.services import ProjectService
from apps.projects.adapters import project_to_dict
from apps.projects.serializers import ProjectCreateSerializer


def _asana_error(message, help_msg=""):
    return {"errors": [{"message": message, "help": help_msg}]}


class ProjectsListCreateView(APIView):
    """Handles GET /projects and POST /projects

    - Authenticated via `X-User-GID` header (TEMP).
    - Uses `ProjectService` for ORM operations.
    - Returns Asana-style envelopes.
    """

    def _get_authenticated_user(self, request):
        user_gid = request.headers.get("X-User-GID")
        if not user_gid:
            return None, Response(_asana_error("Missing X-User-GID header"), status=status.HTTP_401_UNAUTHORIZED)

        try:
            user = UserService.get_user_by_gid(user_gid)
            return user, None
        except ValidationError:
            return None, Response(_asana_error("Invalid X-User-GID header"), status=status.HTTP_401_UNAUTHORIZED)
        except ObjectDoesNotExist:
            return None, Response(_asana_error("User not found"), status=status.HTTP_404_NOT_FOUND)

    def get(self, request):
        user, err_response = self._get_authenticated_user(request)
        if err_response:
            return err_response

        workspace_gid = request.query_params.get("workspace")
        limit = request.query_params.get("limit", 50)

        try:
            projects = ProjectService.list_projects(workspace_gid=workspace_gid, limit=limit)
        except ValidationError as e:
            return Response(_asana_error(str(e)), status=status.HTTP_400_BAD_REQUEST)

        data = [project_to_dict(p) for p in projects]
        return Response({"data": data, "next_page": None}, status=status.HTTP_200_OK)

    def post(self, request):
        user, err_response = self._get_authenticated_user(request)
        if err_response:
            return err_response

        serializer = ProjectCreateSerializer(data=request.data)
        if not serializer.is_valid():
            # Flatten serializer errors for Asana-style response
            return Response(_asana_error(str(serializer.errors)), status=status.HTTP_400_BAD_REQUEST)

        workspace_gid = serializer.validated_data.get("workspace")
        name = serializer.validated_data.get("name")
        owner_gid = serializer.validated_data.get("owner")

        try:
            project = ProjectService.create_project(workspace_gid=workspace_gid, name=name, owner_gid=owner_gid)
        except ValidationError as e:
            return Response(_asana_error(str(e)), status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist as e:
            return Response(_asana_error(str(e)), status=status.HTTP_404_NOT_FOUND)

        return Response({"data": project_to_dict(project)}, status=status.HTTP_201_CREATED)


class ProjectDetailView(APIView):
    """Handles GET /projects/{project_gid}
    """

    def _get_authenticated_user(self, request):
        user_gid = request.headers.get("X-User-GID")
        if not user_gid:
            return None, Response(_asana_error("Missing X-User-GID header"), status=status.HTTP_401_UNAUTHORIZED)

        try:
            user = UserService.get_user_by_gid(user_gid)
            return user, None
        except ValidationError:
            return None, Response(_asana_error("Invalid X-User-GID header"), status=status.HTTP_401_UNAUTHORIZED)
        except ObjectDoesNotExist:
            return None, Response(_asana_error("User not found"), status=status.HTTP_404_NOT_FOUND)

    def get(self, request, project_gid):
        user, err_response = self._get_authenticated_user(request)
        if err_response:
            return err_response

        try:
            project = ProjectService.get_project_by_gid(project_gid)
        except ValidationError as e:
            return Response(_asana_error(str(e)), status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist as e:
            return Response(_asana_error(str(e)), status=status.HTTP_404_NOT_FOUND)

        return Response({"data": project_to_dict(project)}, status=status.HTTP_200_OK)
from django.shortcuts import render

# Create your views here.
