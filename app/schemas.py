from datetime import datetime
from decimal import Decimal
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


ProviderId = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=2, max_length=64)
]
AccountReference = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=3, max_length=64)
]
CurrencyCode = Annotated[
    str, StringConstraints(pattern=r"^[A-Z]{3}$", min_length=3, max_length=3)
]


class FinancialRecordIn(BaseModel):
    """Normalized example record shared between participating systems."""

    model_config = ConfigDict(extra="forbid")

    provider_id: ProviderId
    account_reference: AccountReference
    currency: CurrencyCode
    balance: Annotated[Decimal, Field(max_digits=18, decimal_places=2)]
    as_of: datetime


class FinancialRecordOut(FinancialRecordIn):
    record_id: UUID
    status: str = "accepted"


class HealthResponse(BaseModel):
    status: str = "ok"
    service: str = "financial-data-interoperability-demo"
