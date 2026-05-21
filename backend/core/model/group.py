from pydantic import BaseModel, ConfigDict


class Group(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    faculty_id: int
    faculty_name: str
    faculty_abbr: str
