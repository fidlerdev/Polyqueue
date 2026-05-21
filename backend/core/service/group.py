from typing import Never

from sqlalchemy.exc import IntegrityError

from core.model import Group
from core.scraper.group import (
    GroupScraper,
    ScrapedFaculty,
    ScrapedFaculties,
    ScrapedGroups,
)
import core.exception as exc
from infra.db.repository import DBGroupRepository


class GroupService:

    def __init__(self, groups: DBGroupRepository, scraper: GroupScraper):
        self.groups = groups
        self.scraper = scraper

    async def scrap_faculties(self) -> ScrapedFaculties:
        return await self.scraper.get_faculties()

    async def scrap_groups(self, faculty: ScrapedFaculty) -> ScrapedGroups:
        return await self.scraper.get_groups(faculty)

    async def create_group(self, group: Group) -> Group:
        try:
            db_group = await self.groups.add_group(
                id=group.group_id,
                name=group.name,
                faculty_id=group.faculty_id,
                faculty_name=group.faculty_name,
                faculty_abbr=group.faculty_abbr,
            )
            return Group.model_validate(db_group)
        except IntegrityError as exc:
            raise exc.GroupAlreadyExists(group.name, group.group_id) from exc

    async def get_group(self, id: int) -> Group | Never:
        db_group = await self.groups.get_group(id)
        if db_group:
            return Group.model_validate(db_group)
        raise exc.GroupNotFound

    async def resolve_faculty(self, faculty_id: int) -> ScrapedFaculty:
        """Находит объект ScrapedFaculty по id факультета"""
        data = await self.scraper.get_faculties()
        for f in data.faculties:
            if f.faculty_id == faculty_id:
                return f
        raise exc.FacultyNotFound(faculty_id)

    async def get_groups(self, faculty_id: int) -> list[Group]:
        scraped_faculty = await self.resolve_faculty(faculty_id)
        return [
            Group(
                id=sc_gr.group_id,
                name=sc_gr.name,
                faculty_id=scraped_faculty.faculty_id,
                faculty_name=scraped_faculty.name,
                faculty_abbr=scraped_faculty.abbr,
            )
            for sc_gr in (await self.scrap_groups(scraped_faculty)).groups
        ]
