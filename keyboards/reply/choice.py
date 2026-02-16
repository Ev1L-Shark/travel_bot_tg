from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def choice() -> ReplyKeyboardMarkup:
    """
    Создание Reply Keyboard, для ответа на простые вопросы.
    :return: Клавиатура.
    """
    keyboard = ReplyKeyboardMarkup(True, True)
    keyboard.row(KeyboardButton('Да'),KeyboardButton('Нет'))
    return keyboard