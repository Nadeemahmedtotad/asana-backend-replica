from rest_framework import serializers


class WebhookSerializer(serializers.Serializer):
    gid = serializers.CharField()
    resource = serializers.CharField()
    target = serializers.URLField()
    active = serializers.BooleanField()
    resource_type = serializers.CharField(default="webhook")
