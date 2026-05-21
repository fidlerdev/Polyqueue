from pydantic import BaseModel
from httpx import AsyncClient

from core.cache import CachedValue


class LessonScraperSettings(BaseModel):
    ...


class WeekModel(BaseModel):
    date_start: str  # "2026.05.18"
    date_end: str    # "2026.05.24"
    is_odd: bool


class TypeObjModel(BaseModel):
    id: int
    name: str
    abbr: str


class FacultyModel(BaseModel):
    id: int
    name: str
    abbr: str


class GroupModel(BaseModel):
    id: int
    name: str
    level: int
    type: str      # "common"
    kind: int
    spec: str
    year: int
    faculty: FacultyModel


class TeacherModel(BaseModel):
    id: int
    oid: int
    full_name: str
    first_name: str
    middle_name: str
    last_name: str
    grade: str           # может быть пустой строкой
    chair: str


class BuildingModel(BaseModel):
    id: int
    name: str
    abbr: str
    address: str


class AuditoriesModel(BaseModel):
    id: int
    name: str           # номер аудитории, например "515"
    building: BuildingModel


class LessonModel(BaseModel):
    subject: str
    subject_short: str
    type: int
    additional_info: str
    time_start: str
    time_end: str
    parity: int
    typeObj: TypeObjModel
    groups: list[GroupModel]
    teachers: list[TeacherModel]
    auditories: list[AuditoriesModel]
    webinar_url: str
    lms_url: str


class DayModel(BaseModel):
    weekday: int   # 1 – понедельник, 3 – среда и т.д.
    date: str      # "2026-05-18"
    lessons: list[LessonModel]


class SPbSTUSchedulerResponse(BaseModel):
    week: WeekModel
    days: list[DayModel]
    group: GroupModel


class LessonScraper:
    def __init__(self, settings: LessonScraperSettings, client: AsyncClient):
        self.settings = settings
        self.client = client
