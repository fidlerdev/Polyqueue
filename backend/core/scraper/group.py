import re
import json

from httpx import AsyncClient
from bs4 import BeautifulSoup
from pydantic import BaseModel

from core.cache import CachedValue


class GroupScraperSettings(BaseModel):
    base_url: str = "https://ruz.spbstu.ru"

    faculty_page_path: str = "/"
    faculty_tag: str = "li"
    faculty_tag_class: str = "faculty-list__item"
    faculty_id_re_pattern: str = "\\d+"
    faculty_json_pattern: str = r"window\.__INITIAL_STATE__ = (?P<faculties>.+);"

    group_tag: str = "li"
    group_tag_class: str = "groups-list__item"
    group_id_re_pattern: str = "\\d+$"


class ScrapedFaculty(BaseModel):
    name: str
    abbr: str
    href: str
    faculty_id: int


class ScrapedFaculties(BaseModel):
    faculties: list[ScrapedFaculty]
    count: int


class ScrapedGroup(BaseModel):
    name: str
    href: str
    group_id: int


class ScrapedGroups(BaseModel):
    groups: list[ScrapedGroup]
    count: int


class GroupScraper:
    def __init__(self, settings: GroupScraperSettings, client: AsyncClient):
        self._faculties_cache: CachedValue[ScrapedFaculties] = CachedValue(
            None, 60*60*60*10
        )
        self._groups_cache: CachedValue[ScrapedGroups] = CachedValue(
            None, 60*60*60*10
        )
        self.settings = settings
        self.client = client

    async def get_faculties(self) -> ScrapedFaculties:
        if self._faculties_cache.value:
            return self._faculties_cache.value

        response = await self.client.get(
            "".join((self.settings.base_url, self.settings.faculty_page_path))
        )
        soup = BeautifulSoup(response.text, "lxml")

        faculty_lis = soup.find_all(
            self.settings.faculty_tag,
            attrs={"class": self.settings.faculty_tag_class},
            recursive=True
        )

        if len(faculty_lis) == 0:
            return ScrapedFaculties(faculties=[], count=0)

        def resolve_faculty_abbr(faculty_id: int):
            script_tags = soup.find_all("script")
            for t in script_tags:
                js_code = t.text.strip()
                match = re.search(self.settings.faculty_json_pattern, js_code)
                if not match:
                    continue
                try:
                    js_object = json.loads(match.group("faculties"))
                    for f in js_object.get("faculties", {}).get("data", []):
                        if f["id"] == faculty_id:
                            return f["abbr"]
                except json.JSONDecodeError:
                    pass
            return ""

        faculties = []
        count = 0
        # TODO: Доставать аббревиатуру группы со страницы
        for faculty_li in faculty_lis:
            name = faculty_li.text
            a_tag = faculty_li.find("a")
            href = a_tag.get("href")
            if not href:
                continue
            faculty_id_match = re.search(
                self.settings.faculty_id_re_pattern, href)
            if faculty_id_match:
                faculty_id = int(faculty_id_match.group())
            else:
                continue

            faculties.append(ScrapedFaculty(
                name=name,
                href=href,
                abbr=resolve_faculty_abbr(faculty_id),
                faculty_id=faculty_id
            ))
            count += 1
        result = ScrapedFaculties(
            faculties=faculties, count=count)
        self._faculties_cache.value = result
        return result

    async def get_groups(self, faculty: ScrapedFaculty):
        if self._groups_cache.value:
            return self._groups_cache.value

        response = await self.client.get(
            "".join((self.settings.base_url, faculty.href))
        )
        soup = BeautifulSoup(response.text, "lxml")
        group_lis = soup.find_all(
            self.settings.group_tag,
            attrs={"class": self.settings.group_tag_class},
            recursive=True
        )
        if len(group_lis) == 0:
            return ScrapedGroups([], 0)

        groups = []
        count = 0
        for group_li in group_lis:
            name = group_li.text
            a_tag = group_li.find("a")
            href = a_tag.get("href")
            if not href:
                continue
            group_id_match = re.search(self.settings.group_id_re_pattern, href)
            if group_id_match:
                group_id = group_id_match.group()
            else:
                continue
            groups.append(ScrapedGroup(
                name=name,
                href=href,
                group_id=group_id,
            ))
            count += 1

        result = ScrapedGroups(groups=groups, count=count)
        self._groups_cache.value = result
        return result
