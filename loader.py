from telebot import TeleBot
from telebot.storage import StateMemoryStorage
from config_data import config
from database.common.models import db, Weather, OneDayTicket, MonthTicket

storage = StateMemoryStorage()
bot = TeleBot(token=config.BOT_TOKEN, state_storage=storage, use_class_middlewares=True)
db.create_tables([Weather, OneDayTicket, MonthTicket])
