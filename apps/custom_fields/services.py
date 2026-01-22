import uuid
from django.core.exceptions import ValidationError
from apps.custom_fields.models import (
    CustomField,
    CustomFieldEnumOption,
    TaskCustomFieldValue,
)
from apps.workspaces.models import Workspace
from apps.tasks.models import Task


class CustomFieldService:

    @staticmethod
    def create_custom_field(workspace_gid: str, name: str, field_type: str) -> CustomField:
        try:
            workspace_uuid = uuid.UUID(workspace_gid)
        except ValueError:
            raise ValidationError("Invalid workspace gid")

        workspace = Workspace.objects.get(gid=workspace_uuid)

        return CustomField.objects.create(
            name=name,
            field_type=field_type,
            workspace=workspace,
        )

    @staticmethod
    def list_custom_fields(workspace_gid: str):
        return CustomField.objects.filter(workspace__gid=workspace_gid)

    @staticmethod
    def get_custom_field(custom_field_gid: str) -> CustomField:
        try:
            cf_uuid = uuid.UUID(custom_field_gid)
        except ValueError:
            raise ValidationError("Invalid custom field gid")

        return CustomField.objects.get(gid=cf_uuid)

    @staticmethod
    def set_task_custom_field_value(
        task_gid: str,
        custom_field_gid: str,
        value: dict,
    ) -> None:
        task = Task.objects.get(gid=task_gid)
        custom_field = CustomField.objects.get(gid=custom_field_gid)

        obj, _ = TaskCustomFieldValue.objects.get_or_create(
            task=task,
            custom_field=custom_field,
        )

        if custom_field.field_type == "text":
            obj.text_value = value.get("text")
        elif custom_field.field_type == "number":
            obj.number_value = value.get("number")
        elif custom_field.field_type == "enum":
            obj.enum_value = CustomFieldEnumOption.objects.get(
                gid=value.get("enum_option")
            )

        obj.save()

    @staticmethod
    def list_task_custom_fields(task_gid: str):
        return TaskCustomFieldValue.objects.filter(task__gid=task_gid)
