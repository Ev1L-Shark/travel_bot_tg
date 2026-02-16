from telebot.types import Message

from database.common.models import Weather, OneDayTicket, MonthTicket


def save_history_weather(message: Message):
    """
    Функция для сохранения истории поиска погоды в городах, либо странах.
    :param message: Принимает сообщение от пользователя, для записи ID-пользователя,
    для дальнейшего поиска в базе данных
    :return: None
    """
    Weather.create(
        city=message.text,
        telegram_id=message.from_user.id
    ).save()


def save_history_ticket_day(message: Message, params, cities):
    """
    Функция для сохранения истории поиска билета на определенную дату.
    :param message: Принимает сообщение от пользователя, для записи ID-пользователя,
    для дальнейшего поиска в базе данных.
    :param params: Словарь с параметрами используемыми для запроса к API.
    :param cities: Принимает список из двух городов(город вылета, и прилета).
    :return: None
    """
    OneDayTicket.create(
        telegram_id=message.from_user.id,
        where_from=cities[0],
        where_to=cities[1],
        origin=params["origin"],
        destination=params["destination"],
        departure_at=params["departure_at"],
        return_at=params["return_at"],
        one_way=params["one_way"],
        direct=params["direct"],
        sorting='price',
        currency=params["currency"]
    ).save()


def save_history_ticket_month(message: Message, params, cities):
    """
    Функция для сохранения истории поиска билетов на месяц.
    :param message: Принимает сообщение от пользователя, для записи ID-пользователя,
    для дальнейшего поиска в базе данных
    :param params: Словарь с параметрами используемыми для запроса к API.
    :param cities: Принимает список из двух городов(город вылета, и прилета).
    :return: None
    """
    MonthTicket.create(
        telegram_id=message.from_user.id,
        where_from=cities[0],
        where_to=cities[1],
        origin=params["origin"],
        destination=params["destination"],
        departure_at=params["departure_at"],
        currency=params["currency"]
    ).save()
