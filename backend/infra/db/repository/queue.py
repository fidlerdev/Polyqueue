from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession

from infra.db.schema import DBQueue


class DBQueueRepository:
    def __init__(self, session: AsyncSession):
        self.session: AsyncSession = session

    async def add_queue(self, user_id: int, lesson_id: int):
        db_queue = DBQueue(user_id=user_id, lesson_id=lesson_id)
        self.session.add(db_queue)

    async def update_queue(self, id, **kw):
        stmt = update(DBQueue).where(DBQueue.id == id).values(**kw)
        await self.session.execute(stmt)

    async def delete_queue(self, id):
        db_queue = await self.session.get(DBQueue, id)
        await self.session.delete(db_queue)
