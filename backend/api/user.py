from fastapi import APIRouter, Depends

import core.exception as exc
from core.service import (
    UserService,
    GroupService,
)
from core.model import User, Group


from .dependency import get_user_service, get_group_service


router = APIRouter(prefix="/users")


@router.post("/{id}/create")
async def create_user(id: int, svc: UserService = Depends(get_user_service)) -> User:
    """Создание пользователя при первом входе в приложение"""
    return await svc.create_user(id)


@router.patch("/{id}/edit_fullname/{fullname}")
async def edit_user_fullname(
    id: int,
    fullname: str,
    svc: UserService = Depends(get_user_service)
) -> bool:
    """Меняет имя участника"""
    return await svc.change_name(id, fullname)


@router.patch("/{id}/edit_group")
async def edit_user_group(
    id: int,
    group: Group,
    svc_user: UserService = Depends(get_user_service),
    svc_group: GroupService = Depends(get_group_service),
) -> bool:
    """Меняет группу участника и переводит его в статус pending.
        Пока не будет одобрен администратором группы. Администратор всегда в статусе confirmed
        для своей группы"""
    try:
        group = await svc_group.get_group(group.id)
    except exc.GroupNotFound:
        try:
            group = await svc_group.create_group(group)
        except exc.GroupAlreadyExists:
            # Кто-то успел раньше
            group = await svc_group.get_group(group.id)
    await svc_user.change_group(id, group.id)
    return {"ok": True}
