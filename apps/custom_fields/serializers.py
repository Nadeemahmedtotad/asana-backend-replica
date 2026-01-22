from rest_framework import serializers


class CustomFieldCompactSerializer(serializers.Serializer):
    gid = serializers.CharField()
    name = serializers.CharField()
    resource_type = serializers.CharField(default="custom_field")


class CustomFieldResponseSerializer(CustomFieldCompactSerializer):
    field_type = serializers.CharField()
    enum_options = serializers.ListField(required=False)
