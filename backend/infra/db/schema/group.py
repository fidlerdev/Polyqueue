from sqlalchemy.orm import Mapped, mapped_column

from infra.db import Base


class DBGroup(Base):
    __tablename__ = "group"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    faculty_id: Mapped[int]
    faculty_name: Mapped[str]
    faculty_abbr: Mapped[str]
