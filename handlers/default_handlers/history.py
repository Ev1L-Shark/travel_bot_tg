from telebot.types import Message, ReplyKeyboardRemove

from database.common.database_check import check_history_weather, check_history_ticket_day, check_history_ticket_month
from loader import bot
from keyboards.reply.check_history import check_history



@bot.message_handler(commands=["history"])
def history(message: Message):
    """
    Обработчик команды history, для просмотра истории поиска.
    :param message: Сообщение с командой history
    :return: None
    """
    bot.send_message(message.chat.id, f"Выберите историю каких запросов вы желаете просмотреть!",
                     reply_markup=check_history())
    bot.register_next_step_handler(message, choice_history)


def choice_history(message: Message):
    """
    Извлечение истории из нужной таблицы database и отправка ее пользователю
    :param message: Сообщение от пользователя отправленное с помощью reply_markup
    :return: Вывод истории запросов по нужным параметрам.
    """
    if message.text == 'Погода':
        hist = check_history_weather(message)
        text = ""
        counter = 10
        for h in hist[::-1]:
            counter -= 1
            text += f"{h.city}\n"
            if counter == 0:
                break
        if text != "":
            bot.send_message(message.chat.id, f"Последние 10 городов где вы искали погоду:\n{text}",
                             reply_markup= ReplyKeyboardRemove())
            bot.send_message(message.chat.id, 'Для продолжения работы воспользуйся меню команд.')
        else:
            bot.send_message(message.chat.id, f"История запросов пуста.",
                             reply_markup=ReplyKeyboardRemove())
    elif message.text == 'Билет по дате':
        hist = check_history_ticket_day(message)
        text = ""
        counter = 10
        for h in hist[::-1]:
            counter -= 1
            text += f"Маршрут: {h.where_from}-{h.where_to}. Дата: {h.departure_at}\n"
            if counter == 0:
                break
        if text != "":
            bot.send_message(message.chat.id, f"Последние 10 запросов вашего поиска:\n{text}",
                             reply_markup=ReplyKeyboardRemove())
            bot.send_message(message.chat.id, 'Для продолжения работы воспользуйся меню команд.')
        else:
            bot.send_message(message.chat.id, f"История запросов пуста.",
                             reply_markup=ReplyKeyboardRemove())
            bot.send_message(message.chat.id, 'Для продолжения работы воспользуйся меню команд.')
    elif message.text == 'Билеты на месяц':
        hist = check_history_ticket_month(message)
        text = ""
        counter = 10
        for h in hist[::-1]:
            counter -= 1
            text += f"Маршрут: {h.where_from}-{h.where_to}. Месяц: {h.departure_at}\n"
            if counter == 0:
                break
        if text != "":
            bot.send_message(message.chat.id, f"Последние 10 запросов вашего поиска:\n{text}",
                             reply_markup=ReplyKeyboardRemove())
            bot.send_message(message.chat.id, 'Для продолжения работы воспользуйся меню команд.')
        else:
            bot.send_message(message.chat.id, f"История запросов пуста.",
                             reply_markup=ReplyKeyboardRemove())
            bot.send_message(message.chat.id, 'Для продолжения работы воспользуйся меню команд.')
    else:
        bot.send_message(message.chat.id, 'Истории таких запросов нет, попробуйте ещё раз.',
                         reply_markup=check_history())
        bot.register_next_step_handler(message, choice_history)
