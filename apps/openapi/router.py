from apps.openapi.parser import OpenAPIParser
from apps.openapi.registry import APIRegistry, OperationSpec


def load_openapi_spec():
    parser = OpenAPIParser()

    for path, method, operation in parser.iter_operations():
        operation_id = operation.get("operationId")
        tags = operation.get("tags", [])

        request_schema = (
            operation.get("requestBody", {})
            .get("content", {})
            .get("application/json", {})
            .get("schema")
        )

        response_schema = (
            operation.get("responses", {})
            .get("200", {})
            .get("content", {})
            .get("application/json", {})
            .get("schema")
        )

        normalized_path = path.rstrip("/") or "/"

        APIRegistry.register(
            OperationSpec(
                path=normalized_path,
                method=method,
                operation_id=operation_id,
                request_schema=request_schema,
                response_schema=response_schema,
                tags=tags,
            )
        )

