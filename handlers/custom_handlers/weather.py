from telebot.types import Message

from api.API_weather.api_weather import get_weather
from loader import bot


@bot.message_handler(commands=["weather"])
def weather(message: Message):
    """
    Обработчик команды weather, запрашивает название города/страны где нужно узнать погоду
    :param message: Сообщение с командой weather.
    :return: Результат запроса.
    """
    bot.send_message(message.chat.id, 'Введите нужный город, или страну')
    bot.register_next_step_handler(message, get_weather)
