# Digital Public Infrastructure and Financial Data Interoperability

A small, runnable demonstration of interoperable financial-data exchange using a REST API, JSON, Pydantic validation, and API-key authentication.

## Project scope

This repository demonstrates how a client application can submit a standardized financial record to an API and receive a validated response. It is an educational mock service: it does **not** connect to government platforms, national identity systems, banks, payment rails, or production financial infrastructure.

## Features

- FastAPI REST endpoint for submitting financial records
- Pydantic schemas for request validation and consistent JSON structures
- API-key authentication using the `X-API-Key` header
- Sample Python client
- Automated tests for successful requests, authentication, and validation
- Health-check endpoint

## Repository structure

```text
.
├── app/
│   ├── __init__.py
│   ├── auth.py
│   ├── main.py
│   └── schemas.py
├── client/
│   └── sample_client.py
├── tests/
│   └── test_api.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell
.venv\\Scripts\\Activate.ps1

pip install -r requirements.txt
```

Set an API key (the example default is for local development only):

```bash
# macOS/Linux
export DPI_API_KEY="local-demo-key"
# Windows PowerShell
$env:DPI_API_KEY="local-demo-key"
```

Start the API:

```bash
uvicorn app.main:app --reload
```

Open the interactive API documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## Example request

```bash
curl -X POST "http://127.0.0.1:8000/v1/financial-records" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: local-demo-key" \
  -d '{
    "provider_id": "demo-credit-union",
    "account_reference": "ACCT-001",
    "currency": "KES",
    "balance": 12500.50,
    "as_of": "2026-11-30T12:00:00Z"
  }'
```

The API returns a generated record identifier and the validated record. Do not submit real customer or account information to this demo.

## Run the sample client

With the API running in another terminal:

```bash
python -m client.sample_client
```

The client reads `DPI_API_KEY` from the environment and sends a clearly synthetic example record.

## Run tests

```bash
pytest -q
```

## Interoperability considerations

The example illustrates a few building blocks often found in interoperable digital public infrastructure:

1. **Standardized data contracts:** explicit field names, types, and validation rules.
2. **Authenticated access:** a simple API-key check to illustrate access control.
3. **Machine-readable exchange:** JSON over HTTP with predictable response structures.
4. **Separation of concerns:** client, schema, authentication, and API logic are kept separate.

A production implementation would require substantially more: managed identity and authorization, consent and purpose limitation, encryption and key rotation, audit logging, rate limiting, versioned data standards, governance, operational monitoring, privacy impact assessment, and applicable legal/regulatory controls. The static API key here is for demonstration only.

## Disclaimer

This project is a portfolio/learning prototype, not a production-ready financial service or an endorsement of any specific DPI architecture.


## Local welcome page

Start the API with `uvicorn app.main:app --reload`, then visit `http://127.0.0.1:8000/` for the project overview or `/docs` for interactive endpoint documentation. The page uses synthetic examples only.
