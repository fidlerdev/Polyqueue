from datetime import date as Date

from pydantic import BaseModel, ConfigDict, Field


class Lesson(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: int
    group_id: int
    subject_name: str | None = None
    subject_name_short: str | None = None
    time_start: str | None = None
    time_end: str | None = None
    date: Date | None = Field(default=None, alias="_date")
    weekday: int | None = None
    lesson_type_id: int
