import asyncio
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import FSInputFile

API_TOKEN = "8630184039:AAH59B2fxkkHOsecK0lQGzPZzC0XijQqtmg"
APP_URL = "https://gortul-1.github.io/my-bot-app/"

dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    photo_path = os.path.join(current_dir, "1.png")

    if not os.path.exists(photo_path):
        await message.answer(f"Файл не найден: {photo_path}")
        return

    photo = FSInputFile(photo_path)

    await message.answer_photo(
        photo=photo,
        caption="ДОБРО ПОЖАЛОВАТЬ"
    )


async def main():
    async with Bot(token=API_TOKEN) as bot:
        await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())