import asyncio
import logging
import sys

import settings
from bot.bot import create_bot, create_dp

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def run_polling() -> None:
    bot = create_bot(settings.BOT_TOKEN)
    dp = create_dp()

    await bot.delete_webhook(drop_pending_updates=True)
    me = await bot.get_me()
    logger.info("Polling: @%s", me.username)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


def main() -> None:
    try:
        asyncio.run(run_polling())
    except KeyboardInterrupt:
        logger.info("Остановка бота")
        sys.exit(0)


if __name__ == "__main__":
    main()
