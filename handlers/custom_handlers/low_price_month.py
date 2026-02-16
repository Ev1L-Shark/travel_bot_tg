from telebot.types import Message, ReplyKeyboardRemove
from states.request_params import ReqParamMonth
from api.API_ticket.api_ticket import get_city_code, get_ticket_month
from loader import bot
from datetime import datetime
from keyboards.reply.currency import cur


@bot.message_handler(commands=["low_price_month"])
def start(message: Message) -> None:
    """
    Обработчик команды low_price_month, после нее начинает прописанный диалог
    с пользователем для получения информации для запроса.
    :param message: Принимает сообщения с командой.
    :return: Возвращает текущее состояние диалога.
    """
    bot.set_state(message.from_user.id, ReqParamMonth.where_from, message.chat.id)
    bot.send_message(message.chat.id, "Введите город из которого вылетаете")


@bot.message_handler(state="*", commands=["cancel"])
def cancel(message: Message) -> None:
    """
    Обработчик команды cancel, после нее удаляет состояния диалога,
    и даёт возможность заново взаимодействовать с ботом.
    :param message: Принимает сообщение с командой.
    :return: Возвращает бота в исходное состояние.
    """
    bot.delete_state(message.from_user.id, message.chat.id)
    bot.send_message(message.chat.id, "Ваша информация очищена.\nВведите команду заново.",
                    reply_markup=ReplyKeyboardRemove())


@bot.message_handler(state=ReqParamMonth.where_from)
def get_from(message: Message) -> None:
    """
    Принимает название города из которого нужен билет, вызывает функцию с API
    для того, чтобы узнать IATA код города, если город введен корректно то запишем его в словарь.
    Если нет, то нужно чтобы пользователь, отправил правильное название города.
    :param message: Сообщение с названием города.
    :return: Переход к следующему состоянию
    """
    result = get_city_code(message)
    if result != 'error':
        bot.send_message(message.from_user.id, 'Введите город в который летите')
        bot.set_state(message.from_user.id, ReqParamMonth.where_to, message.chat.id)
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['where_from'] = [message.text, result]


@bot.message_handler(state=ReqParamMonth.where_to)
def get_to(message: Message) -> None:
    """
    Принимает название города в который нужен билет, вызывает функцию с API
    для того, чтобы узнать IATA код города, если город введен корректно то запишем его в словарь.
    Если нет, то нужно чтобы пользователь, отправил правильное название города.
    :param message: Сообщение с названием города.
    :return: Переход к следующему состоянию
    """
    result = get_city_code(message)
    if result != 'error':
        bot.send_message(message.from_user.id, 'Укажите первый день месяца(в формате DD.MM.YYYY)')
        bot.set_state(message.from_user.id, ReqParamMonth.first_day, message.chat.id)
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['where_to'] = [message.text, result]


@bot.message_handler(state=ReqParamMonth.first_day)
def get_first_day(message: Message) -> None:
    """
    Принимает дату начала месяца, и проверят её формат, если она соответствует требованию
    то записываем в словарь, иначе ожидается нужный формат.
    :param message: Сообщение с датой.
    :return: Переход к следующему состоянию
    """
    try:
        date = datetime.strptime(message.text, '%d.%m.%Y')
        date_need = date.strftime('%Y-%m-%d')
        bot.send_message(message.from_user.id, 'Укажите в какой валюте искать билеты'
                                               '(воспользуйтесь предложенными вариантами)',
                                                reply_markup=cur())
        bot.set_state(message.from_user.id, ReqParamMonth.currency, message.chat.id)
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['first_day'] = date_need
    except ValueError:
        bot.send_message(message.chat.id, 'Не верный формат даты. Пожалуйста, используйте формат DD.MM.YYYY.')


@bot.message_handler(state=ReqParamMonth.currency)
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
    month = data["first_day"]
    currency = data["currency"]


    params["origin"] = where_from
    params["destination"] = where_to
    params["departure_at"] = month
    params["currency"] = currency
    get_ticket_month(message, params, cities)
    bot.delete_state(message.from_user.id, message.chat.id)


