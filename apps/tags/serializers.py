from rest_framework import serializers


class TagCompactSerializer(serializers.Serializer):
    gid = serializers.CharField()
    name = serializers.CharField()
    resource_type = serializers.CharField(default="tag")
