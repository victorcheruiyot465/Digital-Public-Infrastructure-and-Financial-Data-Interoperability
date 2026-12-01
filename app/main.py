from uuid import uuid4

from fastapi import Depends, FastAPI, status

from app.auth import require_api_key
from app.schemas import FinancialRecordIn, FinancialRecordOut, HealthResponse


app = FastAPI(
    title="Financial Data Interoperability Demo API",
    description=(
        "Educational mock API for exchanging validated financial records. "
        "It does not connect to real financial or government systems."
    ),
    version="1.0.0",
)


@app.get("/health", response_model=HealthResponse, tags=["system"])
def health_check() -> HealthResponse:
    return HealthResponse()


@app.post(
    "/v1/financial-records",
    response_model=FinancialRecordOut,
    status_code=status.HTTP_201_CREATED,
    tags=["financial-data"],
    dependencies=[Depends(require_api_key)],
)
def submit_financial_record(payload: FinancialRecordIn) -> FinancialRecordOut:
    """Validate and acknowledge a synthetic financial record."""
    return FinancialRecordOut(**payload.model_dump(), record_id=uuid4())
