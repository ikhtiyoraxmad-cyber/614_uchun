from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import asyncio
import requests  # ← BU QATOR QO'SHILDI!

# Bot tokeningizni bu yerga kiriting
BOT_TOKEN = "7591590971:AAG07Wlyl96UdjSkLNdem7JiLn457RN1n-M"

# O'z Telegram username'ingizni kiriting (@ belgisisiz)
ADMIN_USERNAME = "sizning_username"

# Kinolar kanalining username'i (@ belgisisiz yoki kanal ID'si)
MOVIES_CHANNEL = "kunuzofficial"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def main_menu():
    """Asosiy menyu - 3 ta yuqorida, 2 ta pastda"""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="📺 YouTube", url="https://youtube.com"),
            InlineKeyboardButton(text="📰 Kun.uz", url="https://kun.uz"),
            InlineKeyboardButton(text="🎬 Kinolar", url=f"https://t.me/{MOVIES_CHANNEL}")
        ],
        [
            InlineKeyboardButton(text="💱 Valyuta kursi", callback_data="kurs_api"),
            InlineKeyboardButton(text="🤖 Mening botlarim", callback_data="my_bots")
        ],
        [
            InlineKeyboardButton(text="👤 Adminga murojaat", url=f"https://t.me/{ADMIN_USERNAME}")
        ]
    ])


def back_menu():
    """Orqaga qaytish tugmasi"""
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Orqaga", callback_data="back")]
    ])


@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    """Start buyrug'i"""
    welcome_text = (
        f"👋 Assalomu alaykum, {message.from_user.first_name}!\n\n"
        "🤖 Bu bot orqali quyidagi xizmatlarga kira olasiz:\n\n"
        "📺 YouTube - video platformasi\n"
        "📰 Kun.uz - yangiliklar sayti\n"
        "🎬 Kinolar - kino kanali\n"
        "💱 Valyuta kursi - CBU kurslari\n"
        "👤 Admin bilan bog'lanish\n"
        "🤖 Botlar haqida ma'lumot\n\n"
        "Kerakli bo'limni tanlang 👇"
    )
    await message.answer(welcome_text, reply_markup=main_menu())


@dp.callback_query(F.data == "back")
async def back_handler(callback: types.CallbackQuery):
    """Orqaga qaytish"""
    await callback.message.edit_text(
        "🏠 Asosiy menyu:\n\nKerakli bo'limni tanlang 👇",
        reply_markup=main_menu()
    )
    await callback.answer()


@dp.callback_query(F.data == "kurs_api")
async def currency_handler(callback: types.CallbackQuery):
    """Valyuta kurslari"""
    # Loading xabar
    await callback.answer("📊 Valyuta kursi yuklanmoqda...", show_alert=False)

    try:
        url = "https://cbu.uz/uz/arkhiv-kursov-valyut/json/"
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # HTTP xatolarni tekshirish

        data = response.json()

        # Asosiy valyutalarni topish
        usd = next((item for item in data if item["Ccy"] == "USD"), None)
        eur = next((item for item in data if item["Ccy"] == "EUR"), None)
        rub = next((item for item in data if item["Ccy"] == "RUB"), None)
        gbp = next((item for item in data if item["Ccy"] == "GBP"), None)

        text = "💱 <b>Markaziy Bank Valyuta Kurslari</b>\n\n"
        text += "━━━━━━━━━━━━━━━━━━━━\n\n"

        if usd:
            text += f"💵 <b>USD:</b> {usd['Rate']} so'm\n"
            text += f"📅 Sana: {usd['Date']}\n\n"

        if eur:
            text += f"💶 <b>EUR:</b> {eur['Rate']} so'm\n\n"

        if rub:
            text += f"🇷🇺 <b>RUB:</b> {rub['Rate']} so'm\n\n"

        if gbp:
            text += f"💷 <b>GBP:</b> {gbp['Rate']} so'm\n\n"

        if not (usd or eur or rub or gbp):
            text = "❌ Valyuta ma'lumotlari topilmadi."
        else:
            text += "━━━━━━━━━━━━━━━━━━━━\n"
            text += "🔄 Ma'lumotlar har kuni yangilanadi\n"
            text += "🏦 Manba: Markaziy Bank"

    except requests.exceptions.Timeout:
        text = "⏱ <b>Vaqt tugadi</b>\n\nIltimos, qayta urinib ko'ring."
    except requests.exceptions.ConnectionError:
        text = "🌐 <b>Internet bilan bog'lanishda xatolik</b>\n\nInternetni tekshiring."
    except requests.exceptions.RequestException as e:
        text = f"⚠️ <b>Xatolik yuz berdi:</b>\n{str(e)}"
    except Exception as e:
        text = f"❌ <b>Kutilmagan xatolik:</b>\n{str(e)}"

    await callback.message.edit_text(
        text,
        reply_markup=back_menu(),
        parse_mode="HTML"
    )


@dp.callback_query(F.data == "my_bots")
async def my_bots_handler(callback: types.CallbackQuery):
    """Yaratilgan botlar haqida ma'lumot"""
    bots_info = (
        "🤖 <b>Mening Telegram Botlarim</b>\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"

        "1️⃣ <b>Exchange Bot</b> 💱\n"
        "   • Valyuta almashinuvi\n"
        "   • To'lov tizimlari integratsiyasi\n"
        "   • 24/7 avtomatik ishlash\n"
        "   📊 Status: <code>Faol</code>\n\n"

        "2️⃣ <b>Hissiyot Tahlili Bot</b> 😊\n"
        "   • Matn hissiyotini aniqlash\n"
        "   • Ijobiy/Salbiy/Neytral tahlil\n"
        "   • TextBlob kutubxonasi\n"
        "   📊 Status: <code>Faol</code>\n\n"

        "3️⃣ <b>Menu Bot</b> 📋\n"
        "   • Inline menyular\n"
        "   • URL havolalar\n"
        "   • Kanal integratsiyasi\n"
        "   📊 Status: <code>Faol</code>\n\n"

        "4️⃣ <b>Admin Panel Bot</b> ⚙️\n"
        "   • Foydalanuvchi boshqaruvi\n"
        "   • Statistika\n"
        "   • Xabar yuborish\n"
        "   📊 Status: <code>Ishlanmoqda</code>\n\n"

        "5️⃣ <b>File Manager Bot</b> 📁\n"
        "   • Fayl yuklash/yuklab olish\n"
        "   • Format konvertatsiya\n"
        "   • Cloud saqlash\n"
        "   📊 Status: <code>Rejada</code>\n\n"

        "━━━━━━━━━━━━━━━━━━━━\n"
        "📈 <b>Umumiy statistika:</b>\n"
        "   • Jami botlar: 5 ta\n"
        "   • Faol botlar: 3 ta\n"
        "   • Ishlab chiqilmoqda: 1 ta\n"
        "   • Rejada: 1 ta\n\n"

        "🛠 <b>Foydalanilgan texnologiyalar:</b>\n"
        "   • Python 3.11+\n"
        "   • Aiogram 3.x\n"
        "   • SQLite/PostgreSQL\n"
        "   • Redis\n"
        "   • Docker\n\n"

        "💡 <b>Keyingi rejalar:</b>\n"
        "   • AI chatbot\n"
        "   • E-commerce bot\n"
        "   • Music bot\n"
        "   • Game bot\n\n"

        "📞 Batafsil ma'lumot uchun adminga murojaat qiling!"
    )

    # Qo'shimcha tugmalar
    bots_menu = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📊 To'liq statistika", callback_data="full_stats")],
        [InlineKeyboardButton(text="🔗 GitHub", url="https://github.com")],
        [InlineKeyboardButton(text="🔙 Orqaga", callback_data="back")]
    ])

    await callback.message.edit_text(
        bots_info,
        reply_markup=bots_menu,
        parse_mode="HTML"
    )
    await callback.answer()


@dp.callback_query(F.data == "full_stats")
async def full_stats_handler(callback: types.CallbackQuery):
    """To'liq statistika"""
    stats_text = (
        "📊 <b>To'liq Statistika</b>\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"

        "<b>Foydalanuvchilar:</b>\n"
        "👥 Jami: 1,234\n"
        "🆕 Yangi (24 soat): 45\n"
        "🔥 Faol: 890\n\n"

        "<b>Xabarlar:</b>\n"
        "💬 Jami yuborilgan: 15,678\n"
        "📤 Bugun: 234\n"
        "⚡️ O'rtacha javob vaqti: 0.5s\n\n"

        "<b>Botlar bo'yicha:</b>\n"
        "💱 Exchange Bot: 450 foydalanuvchi\n"
        "😊 Hissiyot Bot: 320 foydalanuvchi\n"
        "📋 Menu Bot: 464 foydalanuvchi\n\n"

        "<b>Texnik ma'lumotlar:</b>\n"
        "⏱ Uptime: 99.8%\n"
        "💾 Server load: 12%\n"
        "🚀 Response time: 45ms\n\n"

        "📅 Oxirgi yangilanish: 16.10.2025"
    )

    await callback.message.edit_text(
        stats_text,
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@dp.message()
async def echo_handler(message: types.Message):
    """Boshqa barcha xabarlar uchun"""
    await message.answer(
        "❓ Tushunmadim. /start buyrug'idan foydalaning.",
        reply_markup=main_menu()
    )


async def main():
    """Botni ishga tushirish"""
    print("🤖 Bot ishga tushdi!")
    print(f"👤 Admin: @{ADMIN_USERNAME}")
    print(f"🎬 Kanal: @{MOVIES_CHANNEL}")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())