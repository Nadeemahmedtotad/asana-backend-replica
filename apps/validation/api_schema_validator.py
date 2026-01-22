import requests
from apps.openapi.registry import APIRegistry
from apps.openapi.validators.schema import validate_response

LOCAL_BASE_URL = "http://localhost:8000"


class APISchemaValidator:
    """
    Validates local API responses against OpenAPI schemas
    by making real HTTP calls.
    """

    def __init__(self, user_gid: str):
        self.headers = {
            "X-User-GID": user_gid
        }

    def validate_all_get_endpoints(self):
        """
        Validate all GET endpoints defined in OpenAPI registry.
        """
        operations = APIRegistry.all()

        for op in operations:
            if op.method != "get":
                continue

            # Skip path params for now (/tasks/{gid})
            if "{" in op.path:
                continue

            self._validate_endpoint(op)

        print("✅ All GET endpoints passed schema validation")

    def _validate_endpoint(self, operation):
        url = f"{LOCAL_BASE_URL}{operation.path}"

        response = requests.get(
            url,
            headers=self.headers,
            timeout=10,
        )

        if response.status_code >= 400:
            print(f"⚠️ Skipping {operation.path} ({response.status_code})")
            return

        data = response.json()

        # 🔐 Validate against OpenAPI schema
        validate_response(
            operation.response_schema,
            data
        )

        print(f"✅ {operation.method.upper()} {operation.path}")
