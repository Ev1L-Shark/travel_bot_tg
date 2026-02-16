import os
from dotenv import load_dotenv, find_dotenv

if not find_dotenv():
    exit("Переменные окружения не загружены т.к отсутствует файл .env")
else:
    load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY_WEATHER = os.getenv("API_KEY_WEATHER")
API_KEY_AIR_TICKET = os.getenv("API_KEY_AIR_TICKET")
DEFAULT_COMMANDS = (
    ("start", "Запустить бота"),
    ("help", "Вывести справку"),
    ("weather", "Погода в стране, либо городе"),
    ("low_price_day", "Авиабилеты на определенную дату"),
    ("low_price_month", "Авиабилеты на месяц"),
    ("history", "История запросов"),
    ("cancel", "Выход из поисковика билетов")
)

