from telegram import Update
from telegram.ext import CommandHandler, ContextTypes

from utils.keyboards import get_main_menu_keyboard


class StartHandler:
    def __init__(self, bot):
        self.bot = bot
        self.handler = CommandHandler('start', start)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = get_main_menu_keyboard()
    await update.message.reply_text(
        "Привет! Я помогу тебе пройти тест или связаться с поддержкой. Что ты хочешь сделать?",
        reply_markup=keyboard
    )
