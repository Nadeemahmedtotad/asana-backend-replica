from apps.custom_fields.models import CustomField, TaskCustomFieldValue


def custom_field_to_dict(cf: CustomField) -> dict:
    data = {
        "gid": str(cf.gid),
        "name": cf.name,
        "resource_type": "custom_field",
        "type": cf.field_type,
    }

    if cf.field_type == CustomField.TYPE_ENUM:
        data["enum_options"] = [
            {
                "gid": str(opt.gid),
                "name": opt.name,
                "resource_type": "enum_option",
            }
            for opt in cf.enum_options.all()
        ]

    return data


def task_custom_field_value_to_dict(value: TaskCustomFieldValue) -> dict:
    result = custom_field_to_dict(value.custom_field)

    if value.custom_field.field_type == "text":
        result["text_value"] = value.text_value
    elif value.custom_field.field_type == "number":
        result["number_value"] = value.number_value
    elif value.custom_field.field_type == "enum":
        result["enum_value"] = (
            {
                "gid": str(value.enum_value.gid),
                "name": value.enum_value.name,
                "resource_type": "enum_option",
            }
            if value.enum_value
            else None
        )

    return result
