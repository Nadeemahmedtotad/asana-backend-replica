from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.users.services import UserService
from apps.users.adapters import user_to_dict
from apps.users.models import User
from django.core.exceptions import ValidationError
from django.http import Http404

class UserDetailView(APIView):

    def get(self, request, user_gid: str):
        try:
            user = UserService.get_user_by_gid(user_gid)
        except ValidationError:
            return Response(
                {
                    "errors": [
                        {
                            "message": "Invalid user GID",
                            "help": "The provided user GID is not valid"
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
                            "help": "The user with the given gid does not exist"
                        }
                    ]
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(
            {"data": user_to_dict(user)},
            status=status.HTTP_200_OK,
        )
    

class UserListView(APIView):
    """
    GET /users
    """

    def get(self, request):
        try:
            limit = int(request.query_params.get("limit", 50))
        except ValueError:
            limit = 50

        users = UserService.list_users(limit=limit)

        return Response(
            {
                "data": [user_to_dict(u) for u in users],
                "next_page": None,
            },
            status=status.HTTP_200_OK,
        )
    
class UserMeView(APIView):
    """GET /users/me

    Authentication is mocked via the `X-User-GID` header. The view uses
    `UserService.get_user_by_gid` and `user_to_dict` to produce the response.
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

        return Response({"data": user_to_dict(user)}, status=status.HTTP_200_OK)