import uuid
from typing import Optional,List
from django.core.exceptions import ValidationError
from apps.users.models import User


class UserService:

    @staticmethod
    def create_user(name: str, email: Optional[str] = None) -> User:
        return User.objects.create(name=name, email=email)

    @staticmethod
    def get_user_by_gid(gid: str) -> User:
        try:
            gid_uuid = uuid.UUID(gid)
        except ValueError:
            raise ValidationError("Invalid user gid")

        return User.objects.get(gid=gid_uuid)

    @staticmethod
    def list_users(limit: int = 50) -> List[User]:
        return list(
            User.objects.filter(is_active=True).order_by("id")[:limit]
        )