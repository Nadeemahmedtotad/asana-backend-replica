import uuid
from django.db import models
from apps.workspaces.models import Workspace
from apps.tasks.models import Task


class CustomField(models.Model):
    """
    Definition of a custom field.
    """

    TYPE_TEXT = "text"
    TYPE_NUMBER = "number"
    TYPE_ENUM = "enum"

    FIELD_TYPE_CHOICES = [
        (TYPE_TEXT, "Text"),
        (TYPE_NUMBER, "Number"),
        (TYPE_ENUM, "Enum"),
    ]

    id = models.BigAutoField(primary_key=True)

    gid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )

    name = models.CharField(max_length=255)

    field_type = models.CharField(
        max_length=20,
        choices=FIELD_TYPE_CHOICES,
    )

    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name="custom_fields",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "custom_fields"

    def __str__(self):
        return self.name


class CustomFieldEnumOption(models.Model):
    """
    Enum options for enum-type custom fields.
    """

    id = models.BigAutoField(primary_key=True)

    gid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )

    custom_field = models.ForeignKey(
        CustomField,
        on_delete=models.CASCADE,
        related_name="enum_options",
    )

    name = models.CharField(max_length=255)

    class Meta:
        db_table = "custom_field_enum_options"

    def __str__(self):
        return self.name


class TaskCustomFieldValue(models.Model):
    """
    Value of a custom field on a task.
    """

    id = models.BigAutoField(primary_key=True)

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="custom_field_values",
    )

    custom_field = models.ForeignKey(
        CustomField,
        on_delete=models.CASCADE,
        related_name="task_values",
    )

    text_value = models.TextField(null=True, blank=True)
    number_value = models.FloatField(null=True, blank=True)

    enum_value = models.ForeignKey(
        CustomFieldEnumOption,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
    )

    class Meta:
        db_table = "task_custom_field_values"
        unique_together = ("task", "custom_field")
