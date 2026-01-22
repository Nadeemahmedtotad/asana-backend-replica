from rest_framework.response import Response
from rest_framework import status

from apps.openapi.registry import APIRegistry
from apps.openapi.crud.base import handle_read
from apps.openapi.validators.schema import validate_response
from rest_framework.views import APIView



class OpenAPIDispatchView(APIView):
    """
    Catch-all dispatcher for OpenAPI-defined endpoints.
    Uses standard DRF lifecycle to avoid renderer issues.
    """

    def _handle(self, request):
        raw_path = request.path_info.rstrip("/") or "/"
        method = request.method.lower()

        operation = (
            APIRegistry.get(method, raw_path)
            or APIRegistry.match(method, raw_path)
        )

        if not operation:
            return Response(
                {"errors": [{"message": "Not found"}]},
                status=status.HTTP_404_NOT_FOUND,
            )

        # Extract path params
        path_params = operation.extract_path_params(raw_path)

        if method == "get":
            response = handle_read(operation, request, path_params)

            # 🔐 Validate against OpenAPI schema
            validate_response(
                operation.response_schema,
                response.data
            )

            return response

        return Response(
            {"errors": [{"message": "Not implemented"}]},
            status=status.HTTP_501_NOT_IMPLEMENTED,
        )
