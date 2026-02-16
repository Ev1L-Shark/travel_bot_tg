from telebot.types import Message

from database.common.models import Weather, OneDayTicket, MonthTicket

def check_history_weather(message: Message):
    """
    Функция для запроса истории запросов погоды в городах либо странах.
    :param message: Принимает сообщение от пользователя содержащее его ид, и ищет в таблице
    записи соответствующие этому пользователю.
    :return: Возвращает список story, состоящий из всей истории запросов пользователя по данной категории
    """
    story = [need_record for need_record in Weather.select().where(Weather.telegram_id == message.chat.id)]
    return story


def check_history_ticket_day(message: Message):
    """
    Функция для запроса истории поиска авиабилета по дате.
    :param message: Принимает сообщение от пользователя содержащее его ид, и ищет в таблице
    записи соответствующие этому пользователю.
    :return:Возвращает список story, состоящий из всей истории запросов пользователя по данной категории.
    """
    story = [need_record for need_record in OneDayTicket.select().where(OneDayTicket.telegram_id == message.chat.id)]
    return story


def check_history_ticket_month(message: Message):
    """
    Функция для запроса истории поиска авиабилета на месяц.
    :param message: Принимает сообщение от пользователя содержащее его ид, и ищет в таблице
    записи соответствующие этому пользователю.
    :return:Возвращает список story, состоящий из всей истории запросов пользователя по данной категории.
    """
    story = [need_record for need_record in MonthTicket.select().where(MonthTicket.telegram_id == message.chat.id)]
    return story


