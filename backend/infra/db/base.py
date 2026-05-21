from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

from settings import DB_URL


db_engine = create_async_engine(DB_URL)

db_sessionmaker = async_sessionmaker(bind=db_engine)


class Base(DeclarativeBase):
    ...
