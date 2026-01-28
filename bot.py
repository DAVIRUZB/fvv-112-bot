from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)
import requests

# =====================
# SOZLAMALAR
# =====================
TOKEN = "7952400262:AAG4QBcuZuNFGDECNpVX-jaBuR5uXZNlpSc"
GROUP_ID = -1003872880523   # FVV guruhi ID

# =====================
# HUDUD ANIQLASH
# =====================
def get_address(lat, lon):
    try:
        url = "https://nominatim.openstreetmap.org/reverse"
        params = {
            "format": "json",
            "lat": lat,
            "lon": lon,
            "zoom": 10
        }
        headers = {"User-Agent": "FVV-112-BOT"}
        r = requests.get(url, params=params, headers=headers, timeout=10)
        data = r.json()
        return data.get("display_name", "Hudud aniqlanmadi")
    except:
        return "Hudud aniqlanmadi"

# =====================
# /start
# =====================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🚨 XAVFLI VAZIYAT"]
    ]
    await update.message.reply_text(
        "⚠️ Favqulodda vaziyatlar bo‘yicha xabar berish xizmati\n\n"
        "Iltimos, davom etish uchun tanlang:",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

# =====================
# HODISA TURLARI
# =====================
async def danger_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🔥 Yong‘in", "🌊 Suv toshqini"],
        ["🏚 Bino qulashi", "💨 Gaz sizishi"],
        ["⚡ Elektr xavfi", "🌀 Zilzila"]
    ]
    await update.message.reply_text(
        "❗ Xavfli vaziyat turini tanlang:",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

# =====================
# HODISA TANLANDI
# =====================
async def set_type(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["type"] = update.message.text

    button = KeyboardButton(
        text="📍 Joylashuvni yuborish",
        request_location=True
    )
    keyboard = ReplyKeyboardMarkup([[button]], resize_keyboard=True, one_time_keyboard=True)

    await update.message.reply_text(
        "📍 Endi hodisa joylashuvini yuboring:",
        reply_markup=keyboard
    )

# =====================
# JOYLASHUV QABUL QILISH
# =====================
async def get_location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    loc = update.message.location
    lat, lon = loc.latitude, loc.longitude

    address = get_address(lat, lon)
    user = update.message.from_user

    maps_link = f"https://maps.google.com/?q={lat},{lon}"

    text = (
        "🚨 YANGI XAVFLI VAZIYAT\n\n"
        f"📌 Turi: {context.user_data.get('type','Noma’lum')}\n"
        f"📍 Hudud: {address}\n\n"
        f"👤 Xabar bergan: {user.full_name}\n"
        f"🆔 User ID: {user.id}\n\n"
        f"📍 Joylashuv:\n{maps_link}"
    )

    await context.bot.send_message(chat_id=GROUP_ID, text=text)

    await update.message.reply_text(
        "✅ Xabaringiz qabul qilindi.\n"
        "👮‍♂️ FVV mutaxassislari ko‘rib chiqmoqda."
    )

# =====================
# ASOSIY FUNKSIYA
# =====================
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Regex("^🚨 XAVFLI VAZIYAT$"), danger_menu))
    app.add_handler(MessageHandler(
        filters.Regex("^(🔥|🌊|🏚|💨|⚡|🌀)"),
        set_type
    ))
    app.add_handler(MessageHandler(filters.LOCATION, get_location))

    print("✅ FVV | 112 bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()