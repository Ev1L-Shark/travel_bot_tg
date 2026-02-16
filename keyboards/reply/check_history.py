from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def check_history() -> ReplyKeyboardMarkup:
    """
    Создание Reply Keyboard, для выбора нужной категории в разделе история.
    :return: Клавиатура.
    """
    keyboard = ReplyKeyboardMarkup(True, True)
    keyboard.row(KeyboardButton('Погода'),
                 KeyboardButton('Билет по дате'),
                 KeyboardButton('Билеты на месяц'))
    return keyboard