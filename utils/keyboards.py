from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_results_keyboard(bot_link, share_text):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔁 Попробовать ещё раз", callback_data="start_quiz")],
        [InlineKeyboardButton("↩️ В главное меню", callback_data="start")],
        [InlineKeyboardButton("📤 Поделиться в Telegram",
                              url=f"https://t.me/share/url?url={bot_link}&text={share_text}")],
        [InlineKeyboardButton("📲 Поделиться в VK",
                              url=f"https://vk.com/share.php?url={bot_link}")]
    ])

def get_main_menu_keyboard():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🐯 Пройти тест", callback_data="start_quiz"),
            InlineKeyboardButton("📞 Поддержка", callback_data="support")
        ],
        [
            InlineKeyboardButton("ℹ️ О боте", callback_data="about"),
            InlineKeyboardButton("🌐 Сайт зоопарка", url="https://moscowzoo.ru")
        ]
    ])
