from telebot.types import Message

from loader import bot


@bot.message_handler(commands=["start"])
def bot_start(message: Message):
    """
    Обработчик команды start, приветствует пользователя.
    :param message: Сообщение с командой start
    :return: None
    """
    bot.send_message(message.chat.id, f"Привет, {message.from_user.full_name}! "
                                      f"Рад приветствовать тебя в боте предназначенном "
                                      f"для поиска дешевых авиабилетов, на определенную дату, либо на целый месяц. "
                                      f"Так же у меня можно узнать погоду где тебе нужно."
                                      f"\nДля начала работы воспользуйся меню команд.")


