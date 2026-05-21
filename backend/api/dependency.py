from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, Request

from core.service import UserService, GroupService
from infra.db.dependency import get_session
from infra.db.repository import (
    DBUserRepository,
    DBGroupRepository,
)


async def get_user_service(session: AsyncSession = Depends(get_session)) -> UserService:
    return UserService(DBUserRepository(session))


async def get_group_service(
    request: Request,
    session: AsyncSession = Depends(get_session)
) -> GroupService:
    scraper = request.app.state.group_scraper
    return GroupService(DBGroupRepository(session), scraper)
