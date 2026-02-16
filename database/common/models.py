from peewee import SqliteDatabase, Model, CharField, IntegerField

db = SqliteDatabase('history.db')


class BaseModel(Model):
    """
    Базовый класс для создания моделей таблицы под разные требования.
    """
    class Meta:
        """
        Класс для связи с базой данной, и для наследования от него дочерних классов.
        В дочерних классах будет дополнительно определено название таблицы.
        """
        database = db


class Weather(BaseModel):
    """
    Класс для создания таблицы хранящей историю поиска погоды.
    """
    class Meta:
        db_table = 'Сities'

    city = CharField(max_length=20)
    telegram_id = IntegerField()


class OneDayTicket(BaseModel):
    """
    Класс для создания таблицы хранящей историю поиска авиабилетов по дате.
    """
    class Meta:
        db_table = 'OneDayTickets'

    telegram_id = IntegerField()
    where_from = CharField(max_length=20)
    where_to = CharField(max_length=20)
    origin = CharField(max_length=20)
    destination = CharField(max_length=20)
    departure_at = CharField(max_length=12)
    return_at = CharField(max_length=12)
    one_way = CharField(max_length=5)
    direct = CharField(max_length=5)
    sorting = 'price'
    currency = CharField(max_length=3)


class MonthTicket(BaseModel):
    """
    Класс для создания таблицы хранящей историю поиска авиабилетов на месяц.
    """
    class Meta:
        db_table = 'MonthTickets'

    telegram_id = IntegerField()
    where_from = CharField(max_length=20)
    where_to = CharField(max_length=20)
    origin = CharField(max_length=20)
    destination = CharField(max_length=20)
    departure_at = CharField(max_length=12)
    currency = CharField(max_length=3)
