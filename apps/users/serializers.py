from rest_framework import serializers
from apps.users.models import User


class UserCompactSerializer(serializers.Serializer):
    gid = serializers.CharField()
    name = serializers.CharField()
    resource_type = serializers.CharField(default="user")


class UserResponseSerializer(UserCompactSerializer):
    email = serializers.EmailField(required=False, allow_null=True)
