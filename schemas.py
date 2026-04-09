from datetime import datetime
from pydantic import BaseModel, HttpUrl

class URLShortenRequest(BaseModel):
    original_url: HttpUrl
    expires_after: int

class URLShortenResponse(BaseModel):
    slug: str
    short_url: str
    expires_at: datetime