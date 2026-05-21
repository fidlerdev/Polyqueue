from pydantic import BaseModel, ConfigDict


class LessonType(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    abbr: str
