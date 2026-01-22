from rest_framework import serializers


class WorkspaceCompactSerializer(serializers.Serializer):
    gid = serializers.UUIDField()
    name = serializers.CharField()
    resource_type = serializers.CharField(default="workspace", read_only=True)


class WorkspaceResponseSerializer(serializers.Serializer):
    # Mirrors WorkspaceCompact per OpenAPI `allOf` composition
    gid = serializers.UUIDField()
    name = serializers.CharField()
    resource_type = serializers.CharField(default="workspace", read_only=True)
