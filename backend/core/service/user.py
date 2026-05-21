from sqlalchemy.ext.asyncio import AsyncSession
from infra.db.repository import DBUserRepository

from core.model import User


class UserService:

    def __init__(self, users: DBUserRepository):
        self.users = users

    async def create_user(self, id: int) -> User:
        db_user = await self.users.get_user(id)
        if db_user:
            return User.model_validate(db_user)
        return User.model_validate(await self.users.add_user(id))

    async def change_name(self, id: int, full_name: str) -> bool:
        is_updated = await self.users.update_user(id, full_name=full_name)
        return is_updated

    async def change_group(self, id: int, group_id: int) -> bool:
        # TODO: Проставить статус pending в связывающую таблице O2M
        is_updated = await self.users.update_user(id, group_id=group_id)
        return is_updated
