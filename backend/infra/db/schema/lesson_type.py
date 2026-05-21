from sqlalchemy.orm import Mapped, mapped_column

from infra.db import Base


class DBLessonType(Base):
    __tablename__ = "lesson_type"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    abbr: Mapped[str]
