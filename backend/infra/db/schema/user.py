from sqlalchemy import BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from infra.db import Base


class DBUser(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)

    full_name: Mapped[str | None] = mapped_column(nullable=True)
    group_id: Mapped[int | None] = mapped_column(
        ForeignKey("group.id"), nullable=True)
