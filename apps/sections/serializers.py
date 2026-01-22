from rest_framework import serializers


class SectionCompactSerializer(serializers.Serializer):
    gid = serializers.CharField()
    name = serializers.CharField()
    resource_type = serializers.CharField(default="section")
