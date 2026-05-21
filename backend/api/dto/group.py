from pydantic import BaseModel


class GroupOut(BaseModel):
    id: int
    name: str
    faculty_id: int
    faculty_name: str
    faculty_abbr: str


class GroupsOut(BaseModel):
    count: int
    groups: list[GroupOut]


class FacultyOut(BaseModel):
    id: int
    name: str
    abbr: str


class FacultiesOut(BaseModel):
    faculties: list[FacultyOut]
    count: int
