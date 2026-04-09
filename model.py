import uuid
import uuid_extension
from datetime import datetime, timezone
from sqlmodel import Field, SQLModel

class Link(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid_extension.uuid7, primary_key=True, nullable=False)

    original_url: str = Field(index=True)
    slug: str = Field(unique=True, index=True)

    is_active: bool = Field(default=True)

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    expires_at: datetime = Field(default=None, index=True)