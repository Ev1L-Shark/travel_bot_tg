from telebot.handler_backends import StatesGroup, State


class ReqParamDay(StatesGroup):
    """
    Класс, предназначенный для управления состояниями, прерываниями с запросами в поездках,
    который включает такие параметры, как место отправки, место назначения и дата поездки.
    Этот класс используется в комплекте, когда необходимо указать параметры для однодневной поездки.
    """
    where_from = State()
    where_to = State()
    departure_date = State()
    return_date = State()
    one_way = State()
    transfer = State()
    currency = State()

class ReqParamMonth(StatesGroup):
    """
    Класс, предназначенный для управления состоянием запросов на поиск билетов на срок — месяц.
    Этот класс используется для сбора информации о поездках с более обширными параметрами.
    """
    where_from = State()
    where_to = State()
    first_day = State()
    currency = State()






