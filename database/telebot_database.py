import os
import sqlite3
from peewee import SqliteDatabase, Model, CharField, IntegerField

db = SqliteDatabase('kosharas_bot_database.db')
path_directory = os.path.dirname(__file__)




