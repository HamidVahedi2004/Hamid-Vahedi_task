from aiogram import Bot, Dispatcher
import asyncio 
import logging
from config import BOT_TOKEN
from handlers import register_handlers

logging.basicConfig(level=logging.INFO)

bot= Bot(token=BOT_TOKEN)
dp= Dispatcher()

async def main():
    # start polling
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())