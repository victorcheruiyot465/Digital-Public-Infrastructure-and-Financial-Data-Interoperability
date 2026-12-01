"""Submit a synthetic record to the local interoperability demo API."""

import os
from datetime import datetime, timezone

import requests


API_URL = os.getenv("DPI_API_URL", "http://127.0.0.1:8000")
API_KEY = os.getenv("DPI_API_KEY", "local-demo-key")


def main() -> None:
    payload = {
        "provider_id": "demo-credit-union",
        "account_reference": "SYNTHETIC-ACCOUNT-001",
        "currency": "KES",
        "balance": "12500.50",
        "as_of": datetime.now(timezone.utc).isoformat(),
    }
    response = requests.post(
        f"{API_URL}/v1/financial-records",
        json=payload,
        headers={"X-API-Key": API_KEY},
        timeout=10,
    )
    response.raise_for_status()
    print(response.json())


if __name__ == "__main__":
    main()
