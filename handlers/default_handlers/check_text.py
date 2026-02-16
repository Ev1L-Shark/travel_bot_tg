from pyexpat.errors import messages
from telebot.types import Message

from loader import bot


@bot.message_handler()
def any_message(message: Message):
    """
    Обработчик любых сообщений.
    :param message: Любое сообщение
    :return: None
    """
    bot.send_message(message.chat.id, f"{message.from_user.full_name}, для правильной работы, используй команды из меню.")
