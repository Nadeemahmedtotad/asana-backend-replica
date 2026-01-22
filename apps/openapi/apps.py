from django.apps import AppConfig


class OpenAPIConfig(AppConfig):
    name = "apps.openapi"

    def ready(self):
        from apps.openapi.router import load_openapi_spec
        load_openapi_spec()
