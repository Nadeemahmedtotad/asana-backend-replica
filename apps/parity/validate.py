import os
import requests

from apps.parity.asana_client import AsanaClient
from apps.parity.comparator import normalize, compare_structures


LOCAL_BASE_URL = os.getenv("LOCAL_BASE_URL", "http://localhost:8000")


def validate_endpoint(path: str, headers: dict):
    """
    Validate local API response against Asana API response
    after normalization.
    """

    # 1️⃣ Local API
    local_resp = requests.get(
        f"{LOCAL_BASE_URL}{path}",
        headers=headers,
        timeout=10,
    )
    local_resp.raise_for_status()
    local_json = local_resp.json()

    # 2️⃣ Asana API
    asana_client = AsanaClient()
    asana_json = asana_client.get(path)

    # 3️⃣ Normalize both
    local_norm = normalize(local_json)
    asana_norm = normalize(asana_json)

    # 4️⃣ Compare
    compare_structures(local_norm, asana_norm)

    print(f"✅ Parity check passed for {path}")
