from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession

from infra.db.schema import DBGroup


class DBGroupRepository:
    def __init__(self, session: AsyncSession):
        self.session: AsyncSession = session

    async def add_group(
        self,
        id: int,
        name: str,
        faculty_id: int,
        faculty_name: str,
        faculty_abbr: str,
    ) -> DBGroup:
        db_group = DBGroup(
            id=id,
            name=name,
            faculty_id=faculty_id,
            faculty_name=faculty_name,
            faculty_abbr=faculty_abbr,
        )
        self.session.add(db_group)
        return db_group

    async def get_group(self, id) -> DBGroup:
        db_group = await self.session.get(DBGroup, id)
        return db_group

    async def update_group(self, id, **kw):
        stmt = update(DBGroup).where(DBGroup.id == id).values(**kw)
        await self.session.execute(stmt)

    async def delete_group(self, id):
        db_group = await self.session.get(DBGroup, id)
        await self.session.delete(db_group)
