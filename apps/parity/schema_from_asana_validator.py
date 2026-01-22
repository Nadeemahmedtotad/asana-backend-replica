import requests
from apps.parity.asana_client import AsanaClient
from apps.parity.comparator import normalize


class AsanaSchemaMismatch(Exception):
    pass


class AsanaSchemaValidator:
    """
    Validates local API response structure
    against real Asana API response structure.
    """

    def __init__(self, local_base_url: str, user_gid: str):
        self.local_base_url = local_base_url.rstrip("/")
        self.headers = {
            "X-User-GID": user_gid
        }
        self.asana = AsanaClient()

    def validate_endpoint(self, path: str):
        # 1️⃣ Local response
        local_resp = requests.get(
            f"{self.local_base_url}{path}",
            headers=self.headers,
            timeout=10,
        )
        local_resp.raise_for_status()
        local_json = local_resp.json()

        # 2️⃣ Asana response
        asana_json = self.asana.get(path)

        # 3️⃣ Normalize both
        local_norm = normalize(local_json)
        asana_norm = normalize(asana_json)

        # 4️⃣ Structural comparison
        self._compare(local_norm, asana_norm)

        print(f"✅ Asana parity schema validated for {path}")

    def _compare(self, local, asana, path="root"):
        if type(local) != type(asana):
            raise AsanaSchemaMismatch(
                f"Type mismatch at {path}: {type(local)} vs {type(asana)}"
            )

        if isinstance(local, dict):
            for key in local.keys():
                if key not in asana:
                    raise AsanaSchemaMismatch(
                        f"Missing key '{key}' at {path}"
                    )
                self._compare(local[key], asana[key], f"{path}.{key}")

        elif isinstance(local, list):
            if not local or not asana:
                return
            self._compare(local[0], asana[0], f"{path}[0]")
