import requests
import json
from telebot.types import Message, ReplyKeyboardRemove
from config_data.config import API_KEY_AIR_TICKET
from database.common.database_save import save_history_ticket_day, save_history_ticket_month
from loader import bot
from datetime import datetime


def get_city_code(message: Message):
    """
    Функция для определения IATA-кода нужного города.
    :param message: Сообщение от пользователя с названием города.
    :return: Если запрос выполнен успешно, возвращает IATA-код, иначе 'error'.
    """
    try:
        city = message.text.strip().lower()
        response = requests.get(f"https://www.travelpayouts.com/widgets_suggest_params?q=Из%20{city}%20в%20{city}",
                                timeout=3)
        try:
            data = json.loads(response.text)
            return data['origin']['iata']
        except KeyError:
            bot.reply_to(message, 'Указанного города не существует, попробуйте снова.')
            return 'error'
    except requests.exceptions.Timeout:
        bot.send_message(message.chat.id, "Запрос превысил время ожидания.")


def get_ticket_day(message: Message, params, cities):
    """
    Формирование запроса к API для поиска билетов на конкретный день.
    :param cities: Название городов для записи в историю поиска.
    :param message: Сообщение от пользователя, для связи с нужным чатом.
    :param params: Словарь с параметрами для запроса.
    :return: Возвращает результат запроса.
    """
    try:
        params['token'] = API_KEY_AIR_TICKET
        response = requests.get('https://api.travelpayouts.com/aviasales/v3/prices_for_dates?',
                                params=params, timeout=3)
        if response.status_code != 200:
            bot.send_message(message.chat.id, 'Произошла ошибка запроса', reply_markup=ReplyKeyboardRemove)
            return None
        data = json.loads(response.text)
        bot.send_message(message.chat.id, 'Найденные билеты:', reply_markup=ReplyKeyboardRemove())
        for key, value in data.items():
            if key == 'data' and value != []:
                save_history_ticket_day(message, params, cities)
                with open('api.txt', 'w', encoding='utf-8') as file:
                    json.dump(data, file, indent=4)
                for result in value:
                    bot.send_message(message.chat.id, f'Номер рейса: {result["flight_number"]}. '
                                                      f'\nАэропорт вылета/прилета: {result["origin_airport"]}/{result["destination_airport"]}'
                                                      f'\nДата и время вылета: {datetime.fromisoformat(result["departure_at"]):%Y-%m-%d %H:%M:%S}. '
                                                      f'Цена в {params["currency"]}: {result["price"]}. '
                                                      f'Кол-во пересадок: {result["transfers"]}.'
                                                      f'\nВремя в полете: {result["duration"]} минут. ')
                bot.send_message(message.chat.id, 'Для продолжения работы воспользуйся меню команд.')
                break
        else:
            bot.send_message(message.chat.id, 'Билеты по данным параметрам не найдены.')
    except requests.exceptions.Timeout:
        bot.send_message(message.chat.id, "Запрос превысил время ожидания.")


def get_ticket_month(message: Message, params, cities):
    """
    Формирование запроса к API для поиска билетов на месяц, и вывод в результате 5 самых дешёвых билетов.
    :param cities: Название городов для записи в историю поиска.
    :param message: Сообщение от пользователя, для связи с нужным чатом.
    :param params: Словарь с параметрами для запроса.
    :return: Возвращает результат запроса.
    """
    try:
        params['token'] = API_KEY_AIR_TICKET
        res = requests.get('http://api.travelpayouts.com/v2/prices/month-matrix?',
                           params=params, timeout=3)
        if res.status_code != 200:
            bot.send_message(message.chat.id, 'Произошла ошибка запроса', reply_markup=ReplyKeyboardRemove)
            return None
        data = json.loads(res.text)
        bot.send_message(message.chat.id, 'Найденные билеты, отсортированные по цене:',
                         reply_markup=ReplyKeyboardRemove())
        for key, value in data.items():
            if key == 'data' and value != []:
                save_history_ticket_month(message, params, cities)
                with open('api1.txt', 'w', encoding='utf-8') as file:
                    json.dump(data, file, indent=4)
                counter = 0
                bot.send_message(message.chat.id, '5 Самых дешёвых билетов:')
                for result in value:
                    counter += 1
                    bot.send_message(message.chat.id, f'Дата вылета: {result["depart_date"]}'
                                                      f'\nАэропорт вылета/прилета: {result["origin"]}/{result["destination"]} '
                                                      f'\nЦена в {params["currency"]}: {result["value"]}. '
                                                      f'Кол-во пересадок: {result["number_of_changes"]}')
                    if counter == 5:
                        break
                bot.send_message(message.chat.id, 'Для продолжения работы воспользуйся меню команд.')
                break
        else:
            bot.send_message(message.chat.id, 'Билеты по данным параметрам не найдены.')
    except requests.exceptions.Timeout:
        bot.send_message(message.chat.id, "Запрос превысил время ожидания. Попробуйте ещё раз")
