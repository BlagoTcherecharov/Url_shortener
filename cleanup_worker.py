from datetime import datetime, timezone
from sqlmodel import select

from database.postgres_connection import session_maker
from database.redis_connection import redis_client
from model import Link


async def cleanup_expired_links():
    now = datetime.now(timezone.utc)

    async with session_maker() as session:
        result = await session.exec(
            select(Link).where(
                Link.is_active == True,
                Link.expires_at < now
            )
        )

        expired_links = result.all()

        for link in expired_links:
            link.is_active = False
            await redis_client.delete(link.slug)

        if expired_links:
            await session.commit()
