from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from lesson import rkm
from lesson import rkmn
from lesson import rkmnm
from lesson import rkmn_1
import asyncio
from aiogram.types import reply_keyboard_markup

API_TOKEN = "8479347115:AAHX0DCpwjDoNIUN96U_ZFPeo2WadscmGa4"
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

photos = [
    "https://www.goaloffame.com/cdn/shop/files/RONALDO_GOAT_ILLUSTRATION_DESIGN.jpg?v=1706630670&width=1946",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQfYDDf-h54Rpzce7peLVPt4qBQY5v0fIbx1Q&s",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQW61iO_aLwDHbvACG-tokJKuRGKvxPTb2Yjw&s",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSsD9TRJSwYnxtseGBn0Mt_hltkZGuXaYfqVw&s",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcThds3bDP-XVze0wvRUC8gl4ToFDeGLj2eNFw&s"
]

@dp.message(Command("start"))
async def start_message(message: types.Message):
    await message.answer(text="Salom! Bizning botimizga xush kelibsiz 😊", reply_markup=rkmn)


@dp.message(Command("help"))
async def help_message(message: types.Message):
    await message.answer("Men sizga yordam bera olaman.\nMavjud komandalar: /start, /help, /about, /photo, /photo_list")


@dp.message(Command("about"))
async def about_message(message: types.Message):
    await message.answer("Bu bot @umarseyityaran_1995 ga tegishli \nuni yoshi 14da U FRONTED va PYTHON dasturchisi \nuning Telegram kanali: t.me/meUmarseyityaran_1995 \nuning Instagram akkaunt: https://www.instagram.com/umarseyityaran_1995/.")


@dp.message(Command("photo"))
async def photo_message(message: types.Message):
    await message.answer_photo(photo=photos[0], caption="Mana sizga bitta rasm 📸")


@dp.message(Command("photo_list"))
async def photo_list_message(message: types.Message):
    for url in photos:
        await message.answer_photo(photo=url, caption="GOAT 🐐")

@dp.message(Command("info"))
async def info_message(message: types.Message):
      await message.answer(text="Buttonlar", reply_markup=rkm)

@dp.message(F.photo)
async def get_photo(message: types.Message):
    await message.reply("Bu rasm")


@dp.message(F.video)
async def get_video(message: types.Message):
    await message.reply("Bu video")


@dp.message(F.location)
async def get_location(message: types.Message):
    await message.reply("Bu lokatsiya")


@dp.message(F.document)
async def get_document(message: types.Message):
    await message.reply("Bu document")


@dp.message(F.text == "start")
async def get_start(message: types.Message):
    await message.answer("Salom! Bizning botimizga hush kelibsiz 😊")

@dp.message(F.text == "🏢 Kompaniya haqida")
async def get_start(message: types.Message):
        await message.answer(text="🏢 Kompaniya haqida ma'lumotlar", reply_markup=rkmnm)

@dp.message(F.text == "⬅️ Ortga")
async def get_start(message: types.Message):
        await message.answer(text="⬅️ Ortga qaytish", reply_markup=rkmn)

@dp.message(F.text == "🇺🇿/🇷🇺 Til")
async def get_start(message: types.Message):
        await message.answer(text="🇺🇿/🇷🇺 Til talash qismi", reply_markup=rkmn_1)

@dp.message(F.text == "photo")
async def send_photo(message: types.Message):
    await message.answer_photo(photo=photos[0], caption="Mana sizga bitta rasm 📸")


@dp.message(F.text == "help")
async def send_help(message: types.Message):
    await message.answer(text="Men sizga yordam bera olaman.\nMavjud komandalar: start, help, about, photo, photo_list ")


@dp.message(F.text == "about")
async def send_about(message: types.Message):
    await  message.answer(text="Bu bot @umarseyityaran_1995 ga tegishli \nuni yoshi 14da U FRONTED va PYTHON dasturchisi.")


@dp.message(F.text == "photo_list")
async def send_photo_list(message: types.Message):
    for url in photos:
        await message.answer_photo(photo=url, caption="GOAT 🐐")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
