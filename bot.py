import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, WebAppInfo
from telegram.ext import (
    Application, CallbackQueryHandler, CommandHandler,
    ContextTypes, MessageHandler, filters,
)

TOKEN = os.environ["BOT_TOKEN"]
GAME_URL = "https://gorec221ssa-hash.github.io/ny-game/"

MAIN_TEXT = "🎄 Главное меню"

def main_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎮 Играть", web_app=WebAppInfo(url=GAME_URL))],
        [InlineKeyboardButton("📖 Правила", callback_data="rules")],
        [InlineKeyboardButton("ℹ️ О боте", callback_data="about")],
    ])

BACK_KB = InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Назад", callback_data="menu")]])

async def show_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(MAIN_TEXT, reply_markup=main_kb())

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    screens = {
        "menu": (MAIN_TEXT, main_kb()),
        "rules": (
            "Ловите яйца, волк!\n"
            "Двигайте волка кнопками ЛЕВО и ПРАВО. Поймали яйцо — +1, пропустили — −1.",
            BACK_KB,
        ),
        "about": ("«Ну, погоди!» — игра внутри Telegram.", BACK_KB),
    }
    text, kb = screens.get(query.data, (MAIN_TEXT, main_kb()))
    await query.edit_message_text(text, reply_markup=kb)

async def on_webapp_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    data = update.effective_message.web_app_data.data
    await update.effective_message.reply_text(f"Результат получен: {data}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler(["start", "menu"], show_menu))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, on_webapp_data))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, show_menu))
    app.run_polling()

if __name__ == "__main__":
    main()
