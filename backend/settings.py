import os

from dotenv import load_dotenv

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_NAME = os.getenv("DB_NAME")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")

DB_URL = f"postgresql+asyncpg://{DB_USER}:{
    DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

BOT_TOKEN = os.getenv("BOT_TOKEN")

_OPTIONAL_ENV = frozenset({"BOT_TOKEN"})


def get_env_variables():
    vars = {}
    for name, value in globals().items():
        if name.startswith("_"):
            continue

        if callable(value) or isinstance(value, type):
            continue

        if hasattr(value, "__module__") and value.__module__ != __name__:
            continue

        vars[name] = value

    return vars


env_vars = get_env_variables()
for name in _OPTIONAL_ENV:
    env_vars.pop(name, None)

missing = [name for name, value in env_vars.items() if value in [None, ""]]

if missing:
    raise EnvironmentError(f"Environment variables not set: {missing}")
