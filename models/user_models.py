from peewee import *
from config_data.config import DB_PATH

db = SqliteDatabase(DB_PATH)


class BaseModel(Model):
    class Meta:
        database = db


class User(BaseModel):
    user_id = IntegerField(primary_key=True)
    user_name = CharField()
    first_name = CharField()
    last_name = CharField(null=True)
    subscribe = BooleanField(default=False)

    def __str__(self):
        return (f'User_id : {self.user_id}, user_name : {self.user_name}, '
                f'first_name : {self.first_name}, last_name : {self.first_name},'
                f'last_name : {self.last_name}, subscribe = {self.subscribe}')


def create_models():
    db.create_tables(BaseModel.__subclasses__())

