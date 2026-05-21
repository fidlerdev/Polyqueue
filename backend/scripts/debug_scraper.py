import asyncio
import httpx
from core.scraper.group import GroupScraper, GroupScraperSettings


async def main():
    async with httpx.AsyncClient(timeout=30) as client:
        scraper = GroupScraper(GroupScraperSettings(), client)
        result = await scraper.get_faculties()
        print(result)
        result = await scraper.get_faculties()
        print(result)
        result = await scraper.get_faculties()
        print(result)
        result = await scraper.get_faculties()
        print(result)
        result = await scraper.get_faculties()
        print(result)

asyncio.run(main())
