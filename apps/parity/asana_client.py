import requests
import os

ASANA_BASE_URL = "https://app.asana.com/api/1.0"


class AsanaClient:
    def __init__(self, token: str | None = None):
        token = token or os.getenv("ASANA_PAT")
        if not token:
            raise ValueError("ASANA_PAT environment variable not set")

        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
        }

    def get(self, path: str, params=None):
        response = requests.get(
            f"{ASANA_BASE_URL}{path}",
            headers=self.headers,
            params=params,
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
