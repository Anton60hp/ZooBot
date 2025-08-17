import random
from contextlib import nullcontext
from random import shuffle

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes, CallbackQueryHandler

from handlers.start import start


class QuizHandler:
    def __init__(self, bot):
        self.bot = bot
        self.handler = CallbackQueryHandler(self.quiz_action)

    async def quiz_action(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

        query = update.callback_query
        await query.answer()
        user_id = update.effective_user.id

        if query.data == "start_quiz":
            self.bot.user_data[user_id] = {"answers": [], "current_q": 0}
            await self.send_question(update, context)
        elif query.data == "support":
            await query.message.reply_text("Поддержка: \npcn@culture.mos.ru")
        elif query.data == "start":
            await start(update, context)
        elif query.data == "about":
            await query.message.reply_text(
                "Этот бот позволяет определить своё тотемное животное. \nИ узнать больше о программе опеки Московского зоопарка.")
        elif user_id in self.bot.user_data:
            self.bot.user_data[user_id]["answers"].append(query.data)
            self.bot.user_data[user_id]["current_q"] += 1
            await self.send_question(update, context)

    async def send_question(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        # Отправляет следующий вопрос пользователю
        user_id = update.effective_user.id
        state = self.bot.user_data.get(user_id)

        if not state:
            return

        q_index = state["current_q"]

        if q_index >= len(self.bot.quiz):
            from handlers.results import ResultsHandler
            await ResultsHandler(self.bot).show_result(update, context)
            return

        q_data = self.bot.quiz[q_index]

        # buttons = [
        #     [InlineKeyboardButton(text, callback_data=animal)]
        #     for text, animal in q_data["answers"]
        # ]
        # shuffle(buttons)
        # reply_markup = InlineKeyboardMarkup(buttons)

        message = q_data["question"]
        random.shuffle(q_data["answers"])
        n = 0
        buttons = []
        for answer, animal in q_data["answers"]:
            n += 1
            message += f"\n{str(n)}. {answer}"
            buttons.append(InlineKeyboardButton(f"{n}.", callback_data=animal))
        buttons = [buttons[i:i+2] for i in range(0, len(buttons), 2)]
        reply_markup = InlineKeyboardMarkup(buttons)
        try:
            await update.callback_query.message.edit_text(
                message,
                reply_markup=reply_markup
            )
        except Exception as e:
            print(f"Ошибка при редактировании сообщения: {e}")
            await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text=message,
                reply_markup=reply_markup
            )
