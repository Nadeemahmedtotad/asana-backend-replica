from rest_framework import serializers


class TaskCompactSerializer(serializers.Serializer):
    gid = serializers.CharField()
    name = serializers.CharField()
    resource_type = serializers.CharField(default="task")


class TaskResponseSerializer(TaskCompactSerializer):
    completed = serializers.BooleanField()
    due_on = serializers.DateField(required=False, allow_null=True)
    assignee = serializers.DictField(required=False, allow_null=True)
    projects = serializers.ListField(required=False)
