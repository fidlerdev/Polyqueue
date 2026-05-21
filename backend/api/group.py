from fastapi import APIRouter, Depends

from .dependency import get_group_service
from api import dto
from core.service import GroupService

router = APIRouter(prefix="/groups")


@router.get("/faculties")
async def get_faculties(
    svc: GroupService = Depends(get_group_service)
) -> dto.FacultiesOut:
    scraped_data = await svc.scrap_faculties()

    return dto.FacultiesOut(
        count=scraped_data.count,
        faculties=[
            dto.FacultyOut(
                id=f.faculty_id,
                name=f.name,
                abbr=f.abbr,
            )
            for f in scraped_data.faculties
        ]
    )


@router.get("/", response_model=None)
async def get_groups(
    faculty_id: int,
    svc: GroupService = Depends(get_group_service)
) -> dto.GroupsOut:
    # return await svc.scrap_groups(faculty)
    groups = await svc.get_groups(faculty_id)
    return dto.GroupsOut(
        count=len(groups),
        groups=[
            dto.GroupOut(
                id=g.id,
                name=g.name,
                faculty_id=g.faculty_id,
                faculty_name=g.faculty_name,
                faculty_abbr=g.faculty_abbr,
            )
            for g in groups
        ]
    )
