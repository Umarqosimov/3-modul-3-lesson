from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

btn = KeyboardButton(text="🏢 Kompaniya haqida")
btn_2 = KeyboardButton(text="📍 Fililallar")
btn_3 = KeyboardButton(text="💼 Bo'sh ish o'rinlari")
btn_4 = KeyboardButton(text="🏠 Menyu")
btn_5 = KeyboardButton(text="🗣 Yangiliklar")
btn_6 = KeyboardButton(text="📞 Kontaktlar/Manzil")
btn_7 = KeyboardButton(text="🇺🇿/🇷🇺 Til")

rkm = ReplyKeyboardMarkup(
    keyboard=[
        [
            btn,btn_2
        ],
        [
            btn_3
        ],
        [
            btn_4, btn_5
        ]
    ], resize_keyboard=True
)
rkmn = ReplyKeyboardMarkup(
    keyboard=[
        [
            btn,btn_2
        ],
        [
            btn_3
        ],
        [
            btn_4, btn_5
        ],
        [
            btn_6, btn_7
        ]
    ], resize_keyboard=True
)
batn = KeyboardButton(text="☕️ Yqin fililallarni ko'rsatish")
batn_1 = KeyboardButton(text="🏢 Bosh ofis")
batn_2 = KeyboardButton(text="Toshkent sh.")
batn_3 = KeyboardButton(text="⬅️ Ortga")
rkmnm = ReplyKeyboardMarkup(
    keyboard=[
        [
            batn,
        ],
        [
            batn_1,batn_2
        ],
        [
            batn_3
        ],
    ], resize_keyboard=True
)
batnn = KeyboardButton(text="🇷🇺 Русский")
batnn_1 = KeyboardButton(text="🇺🇿 O'zbekcha")
batnn_2 = KeyboardButton(text="⬅️ Ortga")
rkmn_1 = ReplyKeyboardMarkup(
    keyboard=[
        [
            batnn, batnn_1
        ],
        [
            batnn_2
        ],
    ], resize_keyboard=True
)
