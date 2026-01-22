# DRF serializers for Asana Project domain
from rest_framework import serializers


class ProjectCompactSerializer(serializers.Serializer):
	gid = serializers.UUIDField()
	name = serializers.CharField()
	workspace = serializers.UUIDField()
	owner = serializers.UUIDField(allow_null=True, required=False)
	resource_type = serializers.CharField(default="project", read_only=True)


class ProjectResponseSerializer(serializers.Serializer):
	gid = serializers.UUIDField()
	name = serializers.CharField()
	workspace = serializers.UUIDField()
	owner = serializers.UUIDField(allow_null=True, required=False)
	resource_type = serializers.CharField(default="project", read_only=True)
	created_at = serializers.DateTimeField(read_only=True)
	modified_at = serializers.DateTimeField(read_only=True)


class ProjectCreateSerializer(serializers.Serializer):
	workspace = serializers.UUIDField()
	name = serializers.CharField()
	owner = serializers.UUIDField(required=False, allow_null=True)

