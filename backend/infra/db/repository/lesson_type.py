from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession

from infra.db.schema import DBLessonType


class DBLessonTypeRepository:
    def __init__(self, session: AsyncSession):
        self.session: AsyncSession = session

    async def add_lesson_type(self, id: int, name: str, abbr: str):
        db_lesson_type = DBLessonType(id=id, name=name, abbr=abbr)
        self.session.add(db_lesson_type)

    async def update_lesson_type(self, id, **kw):
        stmt = update(DBLessonType).where(DBLessonType.id == id).values(**kw)
        await self.session.execute(stmt)

    async def delete_lesson_type(self, id):
        db_lesson_type = await self.session.get(DBLessonType, id)
        await self.session.delete(db_lesson_type)
