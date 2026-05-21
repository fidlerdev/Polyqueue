from contextlib import asynccontextmanager

import uvicorn
import httpx
from fastapi import FastAPI

from api import init


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = httpx.AsyncClient(timeout=30)
    from core.scraper.group import GroupScraper, GroupScraperSettings
    app.state.group_scraper = GroupScraper(GroupScraperSettings(), client)
    yield
    await client.aclose()


app = FastAPI(lifespan=lifespan)
init(app)


def main():
    uvicorn.run("main:app", host="0.0.0.0", port=8089, reload=True)


if __name__ == "__main__":
    main()
