from datetime import date

from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession

from infra.db.schema import DBLesson


class DBLessonRepository:
    def __init__(self, session: AsyncSession):
        self.session: AsyncSession = session

    async def add_lesson(
        self,
        group_id: int,
        lesson_type_id: int,
        subject_name: str | None = None,
        subject_name_short: str | None = None,
        time_start: str | None = None,
        time_end: str | None = None,
        _date: date | None = None,
        weekday: int | None = None,
    ):
        db_lesson = DBLesson(
            group_id=group_id,
            lesson_type_id=lesson_type_id,
            subject_name=subject_name,
            subject_name_short=subject_name_short,
            time_start=time_start,
            time_end=time_end,
            _date=_date,
            weekday=weekday,
        )
        self.session.add(db_lesson)

    async def update_lesson(self, id, **kw):
        stmt = update(DBLesson).where(DBLesson.id == id).values(**kw)
        await self.session.execute(stmt)

    async def delete_lesson(self, id):
        db_lesson = await self.session.get(DBLesson, id)
        await self.session.delete(db_lesson)
