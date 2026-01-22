from rest_framework import serializers


class StoryCompactSerializer(serializers.Serializer):
    gid = serializers.CharField()
    resource_type = serializers.CharField(default="story")


class StoryResponseSerializer(StoryCompactSerializer):
    text = serializers.CharField()
    created_at = serializers.DateTimeField()
    created_by = serializers.DictField()
