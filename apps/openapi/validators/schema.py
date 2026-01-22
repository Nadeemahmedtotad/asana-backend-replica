from jsonschema import validate, ValidationError


class OpenAPISchemaValidationError(Exception):
    pass


def validate_response(schema: dict, data: dict):
    """
    Validate API response against OpenAPI response schema.
    """
    if not schema:
        return  # nothing to validate

    try:
        validate(instance=data, schema=schema)
    except ValidationError as e:
        raise OpenAPISchemaValidationError(
            f"Response schema validation failed: {e.message}"
        )
