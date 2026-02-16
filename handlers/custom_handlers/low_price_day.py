from telebot.types import Message, ReplyKeyboardRemove
from states.request_params import ReqParamDay
from api.API_ticket.api_ticket import get_city_code, get_ticket_day
from loader import bot
from datetime import datetime
from keyboards.reply.skip import skip
from keyboards.reply.currency import cur
from keyboards.reply.choice import choice


@bot.message_handler(commands=["low_price_day"])
def start(message: Message) -> None:
    """
    Обрабатывает команду low_price_day, после нее начинает прописанный диалог
    с пользователем для получения информации для запроса.
    :param message: Принимает сообщения с командой.
    :return: Возвращает текущее состояние диалога.
    """
    bot.set_state(message.from_user.id, ReqParamDay.where_from, message.chat.id)
    bot.send_message(message.chat.id, "Введите город из которого вылетаете")


@bot.message_handler(state="*", commands=["cancel"])
def cancel(message: Message) -> None:
    """
    Обрабатывает команду cancel, после нее удаляет состояния диалога,
    и даёт возможность заново взаимодействовать с ботом.
    :param message: Принимает сообщение с командой.
    :return: Возвращает бота в исходное состояние.
    """
    bot.delete_state(message.from_user.id, message.chat.id)
    bot.send_message(message.chat.id, "Ваша информация очищена.\nВведите команду заново.",
                     reply_markup=ReplyKeyboardRemove())


@bot.message_handler(state=ReqParamDay.where_from)
def get_from(message: Message) -> None:
    """
    Обрабатывает название города из которого нужен билет, вызывает функцию с API
    для того, чтобы узнать IATA код города, если город введен корректно то запишем его в словарь.
    Если нет, то нужно чтобы пользователь, отправил правильное название города.
    :param message: Сообщение с названием города.
    :return: Переход к следующему состоянию
    """
    result = get_city_code(message)
    if result != 'error':
        bot.send_message(message.from_user.id, 'Введите город в который летите')
        bot.set_state(message.from_user.id, ReqParamDay.where_to, message.chat.id)
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['where_from'] = [message.text, result]


@bot.message_handler(state=ReqParamDay.where_to)
def get_to(message: Message) -> None:
    """
    Обрабатывает название города в который нужен билет, вызывает функцию с API
    для того, чтобы узнать IATA код города, если город введен корректно то запишем его в словарь.
    Если нет, то нужно чтобы пользователь, отправил правильное название города.
    :param message: Сообщение с названием города.
    :return: Переход к следующему состоянию
    """
    result = get_city_code(message)
    if result != 'error':
        bot.send_message(message.from_user.id, 'Укажите дату вылета(в формате DD.MM.YYYY)')
        bot.set_state(message.from_user.id, ReqParamDay.departure_date, message.chat.id)
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['where_to'] = [message.text, result]


@bot.message_handler(state=ReqParamDay.departure_date)
def get_departure_date(message: Message) -> None:
    """
    Обрабатывает дату вылета, и проверят её формат, если она соответствует требованию
    то записываем в словарь, иначе ожидается нужный формат.
    :param message: Сообщение с датой.
    :return: Переход к следующему состоянию
    """
    try:
        date = datetime.strptime(message.text, '%d.%m.%Y')
        date_need = date.strftime('%Y-%m-%d')
        bot.send_message(message.from_user.id, 'Если нужен обратный билет укажите '
                                               'дату возвращения(в формате DD.MM.YYYY)'
                                               '\nЕсли билет не нужен, нажмите на кнопку пропустить.',
                         reply_markup=skip())
        bot.set_state(message.from_user.id, ReqParamDay.return_date, message.chat.id)
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['departure_date'] = date_need
    except ValueError:
        bot.send_message(message.chat.id, 'Не верный формат даты. Пожалуйста, используйте формат DD.MM.YYYY.')


@bot.message_handler(state=ReqParamDay.return_date)
def get_return_date(message: Message) -> None:
    """
    Обрабатывает дату возвращения, и проверят её формат, если она соответствует требованию
    то записываем в словарь, либо сообщение "пропустить", тогда в словарь записывается пустое значение
    :param message: Сообщение с датой.
    :return: Переход к следующему состоянию
    """
    if message.text.lower() == 'пропустить':
        bot.send_message(message.from_user.id, 'Ищите рейс без пересадок (да/нет)?', reply_markup=choice())
        bot.set_state(message.from_user.id, ReqParamDay.transfer, message.chat.id)
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['return_date'] = ''
            data['one_way'] = 'true'
    else:
        try:
            date = datetime.strptime(message.text, '%d.%m.%Y')
            date_need = date.strftime('%Y-%m-%d')
            bot.send_message(message.from_user.id, 'Ищите рейс без пересадок (да/нет)?', reply_markup=choice())
            bot.set_state(message.from_user.id, ReqParamDay.transfer, message.chat.id)
            with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
                data['return_date'] = date_need
                data['one_way'] = 'false'
        except ValueError:
            bot.send_message(message.chat.id, 'Не верный формат даты. Пожалуйста, используйте формат DD.MM.YYYY.')


@bot.message_handler(state=ReqParamDay.transfer)
def get_transfer(message: Message) -> None:
    """
    Обрабатывает сообщение, в котором должно быть решение искать билеты с пересадкой или без.
    :param message: Сообщение с ответом Да/Нет.
    :return: Переход к следующему состоянию
    """
    if message.text.lower() == 'да':
        bot.send_message(message.from_user.id, 'Укажите в какой валюте искать билеты'
                                               '(воспользуйтесь предложенными вариантами)',
                                                reply_markup=cur())
        bot.set_state(message.from_user.id, ReqParamDay.currency, message.chat.id)
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['transfer'] = 'true'
    else:
        bot.send_message(message.from_user.id, 'Укажите в какой валюте искать билеты'
                                               '(воспользуйтесь предложенными вариантами)',
                                                reply_markup=cur())
        bot.set_state(message.from_user.id, ReqParamDay.currency, message.chat.id)
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['transfer'] = 'false'


@bot.message_handler(state=ReqParamDay.currency)
def get_currency(message: Message) -> None:
    """
    Обрабатывает валюту в которой искать билеты, выбор осуществляется через reply_markup,
    добавленный в прошлой функции. После этого в словарь params добавляются ответы пользователя
    с ключами. Вызывается функция для запроса к API и в нее передается словарь params.
    :param message: Сообщение с валютой.
    :return: Удаление состояний пользователя и выход из них, для дальнейшей работы.
    """
    params = dict()

    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['currency'] = message.text

    cities = [data["where_from"][0], data["where_to"][0]]

    where_from = data["where_from"][1]
    where_to = data["where_to"][1]
    departure_date = data["departure_date"]
    return_date = data["return_date"]
    one_way = data["one_way"]
    transfer = data["transfer"]
    price = "price"
    currency = data["currency"]

    params["origin"] = where_from
    params["destination"] = where_to
    params["departure_at"] = departure_date
    params["return_at"] = return_date
    params["one_way"] = one_way
    params["direct"] = transfer
    params["sorting"] = price
    params["currency"] = currency
    get_ticket_day(message, params, cities)
    bot.delete_state(message.from_user.id, message.chat.id)
