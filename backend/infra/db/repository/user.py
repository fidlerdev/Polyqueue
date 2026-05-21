from typing import Sequence
from sqlalchemy import update, select, Column
from sqlalchemy.ext.asyncio import AsyncSession

from infra.db.schema import DBUser


class DBUserRepository:
    def __init__(self, session: AsyncSession):
        self.session: AsyncSession = session

    async def add_user(self, id: int) -> DBUser:
        db_user = DBUser(id=id)
        self.session.add(db_user)
        return db_user

    async def get_user(self, id: int) -> DBUser | None:
        db_user = await self.session.get(DBUser).where(DBUser.id == id)
        return db_user

    async def get_users_by_(self, **kw) -> Sequence[DBUser]:
        stmt = select(DBUser)
        conditions = []

        for key, value in kw.items():
            if value is None:
                continue

            column: Column = getattr(DBUser, key, None)
            if column is None:
                raise ValueError(f"Unknown filter field: {key}")

            if isinstance(value, (list, tuple, set)):
                conditions.append(column.in_(value))
            else:
                conditions.append(column == value)

        if conditions:
            stmt = stmt.where(*conditions)

        result = await self.session.scalars(*conditions)
        return result.all()

    async def update_user(self, id, **kw) -> bool:
        if not kw:
            return

        stmt = update(DBUser).where(DBUser.id == id).values(**kw)
        result = await self.session.execute(stmt)
        if result.rowcount == 0:
            return False

        return True

    async def delete_user(self, id):
        db_user = await self.session.get(DBUser, id)
        await self.session.delete(db_user)
