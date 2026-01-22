import yaml
from pathlib import Path


OPENAPI_FILE = Path(__file__).resolve().parent / "asana_oas.yaml"


class OpenAPIParser:
    HTTP_METHODS = {
        "get", "post", "put", "patch", "delete", "head", "options"
    }

    def __init__(self, spec_path: Path = OPENAPI_FILE):
        with open(spec_path, "r") as f:
            self.spec = yaml.safe_load(f)

    def get_paths(self) -> dict:
        return self.spec.get("paths", {})

    def iter_operations(self):
        """
        Yields:
        (path, method, operation_object)
        """
        for path, path_item in self.get_paths().items():
            for method, operation in path_item.items():
                if method.lower() not in self.HTTP_METHODS:
                    continue

                yield path, method.lower(), operation

