from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def cur() -> ReplyKeyboardMarkup:
    """
    Создание Reply Keyboard, для выбора валюты в которой искать билеты.
    :return: Клавиатура.
    """
    keyboard = ReplyKeyboardMarkup(True, True)
    keyboard.row(KeyboardButton('rub'),KeyboardButton('usd'), KeyboardButton('eur'))
    return keyboard