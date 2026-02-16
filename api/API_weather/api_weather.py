import requests
import json
from telebot.types import Message
from config_data.config import API_KEY_WEATHER
from database.common.database_save import save_history_weather
from loader import bot



def get_weather(message: Message):
    """
    Отправляет запроса к API погоды, для получения данных в городе/стране.
    :param message: Сообщения от пользователя с названием города.
    :return: Результат запроса
    """
    try:
        city = message.text.strip().lower()
        res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY_WEATHER}&units=metric')
        if res.status_code != 200:
            bot.reply_to(message, 'Указанного города, или страны не существует, попробуйте снова.')
            bot.register_next_step_handler(message, get_weather)
            return
        data = json.loads(res.text)
        bot.reply_to(message, f"Температура сейчас: {data['main']['temp']} градусов."
                         f"\nСкорость ветра: {data['wind']['speed']:.2f} м/с"
                         f"\nВлажность: {data['main']['humidity']}%")
        bot.send_message(message.chat.id, 'Для продолжения работы воспользуйся меню команд.')
        save_history_weather(message)
    except requests.exceptions.Timeout:
        bot.send_message(message.chat.id, "Запрос превысил время ожидания. Попробуйте ещё раз")
