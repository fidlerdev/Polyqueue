from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession

from infra.db.base import db_sessionmaker


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with db_sessionmaker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
