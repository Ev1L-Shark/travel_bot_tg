from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def skip() -> ReplyKeyboardMarkup:
    """
    Создание Reply Keyboard, для ответа на необязательных вопросов в диалоге.
    :return: Клавиатура.
    """
    keyboard = ReplyKeyboardMarkup(True, True)
    keyboard.add(KeyboardButton('Пропустить'))
    return keyboard