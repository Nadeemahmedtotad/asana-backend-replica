from apps.users.models import User


def user_to_dict(user: User) -> dict:
    return {
        "gid": str(user.gid),
        "name": user.name,
        "email": user.email,
        "resource_type": "user",
    }



def user_to_compact_dict(user: User) -> dict:
    return {
        "gid": str(user.gid),
        "name": user.name,
        "resource_type": "user",
    }