import yaml
from pathlib import Path
from django.conf import settings

# Path to the official Asana OpenAPI spec
OPENAPI_PATH = Path(settings.BASE_DIR) / "asana_oas.yaml"

with open(OPENAPI_PATH, "r") as f:
    openapi_spec = yaml.safe_load(f)
