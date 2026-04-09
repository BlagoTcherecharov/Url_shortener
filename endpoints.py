from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from psycopg import IntegrityError
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from schemas import URLShortenRequest, URLShortenResponse
from model import Link
from database.postgres_connection import get_session
from database.redis_connection import redis_client
from slug_generator import generate_random_slug
from config import DOMAIN

router = APIRouter()

@router.post("/shorten", response_model=URLShortenResponse)
async def shorten_url(shorten_request: URLShortenRequest, session: AsyncSession = Depends(get_session)):
    expire_at = datetime.now(timezone.utc) + timedelta(days = shorten_request.expires_after)

    for _ in range(3):
        generated_slug = generate_random_slug()

        db_link = Link(original_url = str(shorten_request.original_url), slug = generated_slug, expires_at = expire_at)

        try:
            session.add(db_link)
            await session.commit()
            await session.refresh(db_link)
            return {
                "slug": db_link.slug,
                "short_url": f"{DOMAIN}/{db_link.slug}",
                "expires_at": db_link.expires_at
            }
        except IntegrityError:
            await session.rollback()
            continue

    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Could not generate a unique short link. Please try again."
    )

@router.get("/{slug}")
async def get_original_url(slug: str, session: AsyncSession = Depends(get_session)):
    cached_url = await redis_client.get(slug)

    if cached_url:
        return {"original_url": cached_url}

    result = await session.execute(
        select(Link).where(Link.slug == slug)
    )
    link = result.scalar_one_or_none()

    if not link:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Short link not found"
        )

    if not link.is_active:
        raise HTTPException(
            status_code=status.HTTP_410_GONE,
            detail="This short link has expired"
        )

    await redis_client.set(slug, link.original_url, ex=3600)

    return {"original_url": link.original_url}
