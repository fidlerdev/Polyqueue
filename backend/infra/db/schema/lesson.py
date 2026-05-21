from datetime import date

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from infra.db import Base


class DBLesson(Base):
    __tablename__ = "lesson"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    group_id: Mapped[int] = mapped_column(ForeignKey("group.id"))
    subject_name: Mapped[str | None] = mapped_column(nullable=True)
    subject_name_short: Mapped[str | None] = mapped_column(nullable=True)
    time_start: Mapped[str | None] = mapped_column(nullable=True)
    time_end: Mapped[str | None] = mapped_column(nullable=True)
    _date: Mapped[date | None] = mapped_column(nullable=True)
    weekday: Mapped[int | None] = mapped_column(nullable=True)

    lesson_type_id: Mapped[int] = mapped_column(ForeignKey("lesson_type.id"))
