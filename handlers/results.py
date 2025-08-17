import os
from collections import Counter

from telegram import Update, InputFile
from telegram.ext import ContextTypes

from utils.keyboards import get_results_keyboard


class ResultsHandler:
    def __init__(self, bot):
        self.bot = bot
        self.bot_link = "https://t.me/ZooQuizDZBot?start=share"

    async def show_result(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        # Показывает результат теста пользователю
        user_id = update.effective_user.id
        answers = self.bot.user_data[user_id]["answers"]

        if not answers:
            await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text="Вы не ответили ни на один вопрос."
            )
            return

        result = Counter(answers).most_common(1)[0][0]
        result_text = self.bot.results.get(result, "Тебе подходят все животные!")
        message = (
            f"{result_text}\n\n"
            "Хочешь заботиться об этом животном? Узнай больше о программе опеки: "
            "https://moscowzoo.ru/my-animal"
        )

        share_text = f"Я прошёл викторину и получил результат: {result_text} 👉 {self.bot_link}"
        keyboard = get_results_keyboard(self.bot_link, share_text)

        try:
            await update.callback_query.message.delete()
        except Exception as e:
            print(f"Не удалось удалить сообщение: {e}")

        image_path = os.path.join("media", f"{result.lower()}.jpg")

        if os.path.exists(image_path):
            with open(image_path, "rb") as image_file:
                await context.bot.send_photo(
                    chat_id=update.effective_chat.id,
                    photo=InputFile(image_file),
                    caption=message,
                    reply_markup=keyboard
                )
        else:
            await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text=message,
                reply_markup=keyboard
            )
