from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.core.exceptions import ValidationError

from apps.users.services import UserService
from apps.users.models import User
from apps.workspaces.services import WorkspaceService
from apps.workspaces.adapters import workspace_to_dict
from apps.workspaces.models import Workspace


class WorkspacesListView(APIView):
	"""GET /workspaces

	Auth is mocked via `X-User-GID` header. Returns an Asana-style envelope
	with the list of workspaces for the authenticated user.
	"""

	def get(self, request):
		gid = request.headers.get("X-User-GID")

		if not gid:
			return Response(
				{
					"errors": [
						{
							"message": "Authentication credentials were not provided",
							"help": "Add X-User-GID header with a valid user gid",
						}
					]
				},
				status=status.HTTP_401_UNAUTHORIZED,
			)

		try:
			user = UserService.get_user_by_gid(gid)
		except ValidationError:
			return Response(
				{
					"errors": [
						{
							"message": "Invalid X-User-GID",
							"help": "Ensure X-User-GID header contains a valid user gid",
						}
					]
				},
				status=status.HTTP_401_UNAUTHORIZED,
			)
		except User.DoesNotExist:
			return Response(
				{
					"errors": [
						{
							"message": "User not found",
							"help": "The provided X-User-GID does not match any user",
						}
					]
				},
				status=status.HTTP_401_UNAUTHORIZED,
			)

		workspaces = WorkspaceService.list_workspaces_for_user(user)

		return Response(
			{"data": [workspace_to_dict(w) for w in workspaces]},
			status=status.HTTP_200_OK,
		)


class WorkspaceDetailView(APIView):
	"""GET /workspaces/{workspace_gid}

	Validates the `workspace_gid` and returns the workspace in an Asana-style
	response envelope. Uses `WorkspaceService` for data access.
	"""

	def get(self, request, workspace_gid: str):
		try:
			workspace = WorkspaceService.get_workspace_by_gid(workspace_gid)
		except ValidationError:
			return Response(
				{
					"errors": [
						{
							"message": "Invalid workspace GID",
							"help": "The provided workspace GID is not a valid UUID",
						}
					]
				},
				status=status.HTTP_400_BAD_REQUEST,
			)
		except Workspace.DoesNotExist:
			return Response(
				{
					"errors": [
						{
							"message": "Workspace not found",
							"help": "The workspace with the given gid does not exist",
						}
					]
				},
				status=status.HTTP_404_NOT_FOUND,
			)

		return Response({"data": workspace_to_dict(workspace)}, status=status.HTTP_200_OK)


class UserWorkspacesView(APIView):
	"""GET /users/{user_gid}/workspaces

	Validate the `user_gid`, fetch the user via `UserService`, then return
	the list of workspaces for that user using `WorkspaceService`.
	"""

	def get(self, request, user_gid: str):
		try:
			user = UserService.get_user_by_gid(user_gid)
		except ValidationError:
			return Response(
				{
					"errors": [
						{
							"message": "Invalid user GID",
							"help": "The provided user GID is not a valid UUID",
						}
					]
				},
				status=status.HTTP_400_BAD_REQUEST,
			)
		except User.DoesNotExist:
			return Response(
				{
					"errors": [
						{
							"message": "User not found",
							"help": "The user with the given gid does not exist",
						}
					]
				},
				status=status.HTTP_404_NOT_FOUND,
			)

		workspaces = WorkspaceService.list_workspaces_for_user(user)

		return Response(
			{"data": [workspace_to_dict(w) for w in workspaces]},
			status=status.HTTP_200_OK,
		)
