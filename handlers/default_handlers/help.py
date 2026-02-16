from telebot.types import Message

from config_data.config import DEFAULT_COMMANDS
from loader import bot


@bot.message_handler(commands=["help"])
def bot_help(message: Message) -> None:
    """
    Обработчик команды help, выводит справку о доступных командах бота, и его возможностях
    :param message: Сообщение с командой help
    :return: None
    """
    text = [f"/{command} - {desk}" for command, desk in DEFAULT_COMMANDS]
    bot.send_message(message.chat.id, "Справка по командам бота:")
    bot.send_message(message.chat.id, "\n".join(text))
    bot.send_message(message.chat.id, 'Для продолжения работы выбери одну из команд')
