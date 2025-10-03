from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
import asyncio

API_TOKEN = "8371191474:AAEiCjPSuKM-FwFbaN_J1NqZ-DZsqu45XIU"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_message(message: types.Message):
    await message.answer("Salom! Bizning Echo botimizga xush kelibsiz 😊")

@dp.message(F.text)
async def echo_message(message: types.Message):
    await message.answer(message.text)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
