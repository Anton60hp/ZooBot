import json

from typing import Dict, Any, List

from telegram import MenuButtonCommands
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

from handlers.quiz import QuizHandler
from handlers.start import StartHandler


class QuizBot:
    def __init__(self, token: str):
        self.token = token
        self.user_data: Dict[int, Dict[str, Any]] = {}
        self.quiz: List[Dict[str, Any]] = []
        self.results: Dict[str, str] = {}

        self._load_data()
        self.app = Application.builder().token(self.token).build()
        self._setup_handlers()

    def _load_data(self) -> None:
        # Загружает данные вопросов и результатов из JSON файлов
        with open('data/questions.json', 'r', encoding='utf-8') as file:
            self.quiz = json.load(file)

        with open('data/results.json', 'r', encoding='utf-8') as file:
            self.results = json.load(file)

    def _setup_handlers(self) -> None:
        # Настраивает обработчики команд и callback'ов
        self.app.add_handler(StartHandler(self).handler)
        self.app.add_handler(QuizHandler(self).handler)


    def run(self):
        print("Bot started")
        self.app.run_polling()
