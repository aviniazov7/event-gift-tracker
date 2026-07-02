import datetime as dt
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models.transaction import Direction

# NOTE: this schema has a field literally named `date`. We reference the types
# as `dt.date` / `dt.datetime` (module-qualified) so the field name can't
# shadow the type when Pydantic resolves the annotations.


class TransactionBase(BaseModel):
    """Fields shared by create/update/read."""

    person_id: int
    event_id: int
    # Positive money only; bounds mirror the Numeric(10, 2) DB column.
    amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    direction: Direction
    date: dt.date
    notes: str | None = Field(default=None, max_length=2000)


class TransactionCreate(TransactionBase):
    """Payload for creating a transaction."""


class TransactionUpdate(BaseModel):
    """Partial update — only the provided fields are applied."""

    person_id: int | None = None
    event_id: int | None = None
    amount: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    direction: Direction | None = None
    date: dt.date | None = None
    notes: str | None = Field(default=None, max_length=2000)


class TransactionRead(TransactionBase):
    """Response model returned to clients."""

    id: int
    created_at: dt.datetime

    model_config = ConfigDict(from_attributes=True)


class TransactionFilter(BaseModel):
    """Optional filters for listing transactions. Every field is independent
    and combined with AND in the repository; all-None means "no filtering"."""

    direction: Direction | None = None
    person_id: int | None = None
    event_id: int | None = None
    # Inclusive range on the transaction date.
    date_from: dt.date | None = None
    date_to: dt.date | None = None
    # Inclusive range on the amount. Zero is allowed (it's simply a no-op
    # lower bound) so a UI sending min_amount=0 doesn't get a 422.
    min_amount: Decimal | None = Field(default=None, ge=0)
    max_amount: Decimal | None = Field(default=None, ge=0)
