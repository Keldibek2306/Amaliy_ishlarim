from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
from aiogram.filters import CommandStart
import asyncio

# Bot uchun API token
API_TOKEN = "7217893101:AAHuswRKmoU-wGulibpvtprH2GQZTzfzATM"

# Tabrik matnlari ro'yxati (KO'PAYTIRILGAN)
tabriklar = [
    "🎉 Tugilgan kuning muborak bolsin, {name}!",
    "🌟 Har doim baxtli va omadli bol, {name}!",
    "🥳 Yana bir yil  yana bir imkoniyat! Tabriklayman seni, {name}!",
    "🎂 Dostlik uchun rahmat, {name}. Tugilgan kuning bilan!",
    "💫 Orzularing ushalsin, {name}. Bayraming muborak!",
    "🎈 Hayotingda faqat quvonchli onlar kop bolsin, {name}!",
    "🍰 Bugungi kuning — orzularing sari bir qadam bolsin, {name}!",
    "🌼 Yuzingdan tabassuming aslo ketmasin, {name}!",
    "🎁 Xudoning eng gozal nematlari seni tark etmasin, {name}!",
    "✨ Har bir yangi kuning baxt, salomatlik va shodlik olib kelsin, {name}!",
    "🌷 Hayotingda yaxshi insonlar, yaxshi imkoniyatlar kop bolsin, {name}!",
    "🔥 Har doim orzularing ketidan dadil bor, {name}, tugilgan kuning bilan!",
    "🕊 Ruhing pok, niyating ezgu, yoling yorug bolsin, {name}!",
    "🍀 Baxtli bol, doim kulib yur, {name}, biz seni yaxshi koramiz!",
    "🎊 Bugun sening kuning! Qadring baland, baxting doimiy bolsin, {name}!",
    "🌈 Hayoting rang-barang va mazmunli otsin, {name}!",
    "👑 Sen bir oila, dostlar va jamiyat uchun bebaho insonsan, {name}!",
    "💎 Har bir yiling  oltinga teng bolsin, {name}!",
    "📅 Bugun saning kuning, {name}. Har yiling otganidan kora yaxshiroq bolsin!",
    "🧁 Hayoting senga faqat shirinliklar taqdim etsin, KELDIBEKDAN {name} GA!"
]

# Bot va dispatcher obyektlarini yaratamiz
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# /start buyrug‘iga javob
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Salom! 😊 Menga dostingning ismini yozing va men unga tabrik yo‘llayman!")

# Har qanday xabarni qabul qilib, tabrik yuborish
@dp.message()
async def tabrik_ber(message: Message):
    name = message.text
    javob = "\n\n".join([t.format(name=name) for t in tabriklar])
    await message.answer(javob)

# Botni ishga tushuruvchi funksiya
async def main():
    await dp.start_polling(bot)

# Dastur to‘g‘ridan-to‘g‘ri ishga tushirilganda
if __name__ == "__main__":
    asyncio.run(main())