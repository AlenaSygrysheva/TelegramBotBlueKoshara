from loader import bot
from telebot.types import Message
from keyboards.reply.start_button import gen_markup_rep
from keyboards.inline.startmenu_key import start_markup_inl
import random
from config_data.config import start_phrases
from models.user_models import *
from handlers.default_commands.history import create_request

@bot.message_handler(commands=['start'])
def start_message(message: Message):
    user_id = message.from_user.id
    user_name = message.from_user.username
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name
    img_url = 'https://disk.yandex.ru/i/CJgRTDmPadqI_g'

    try:
        User.create(
            user_id=user_id,
            user_name=user_name,
            first_name=first_name,
            last_name=last_name)
        bot.send_photo(message.chat.id, img_url)
        bot.send_message(message.chat.id, f'Добро пожаловать в телеграм-бот стримера Blue Koshara! Жмак, что вы вывести меню действий👇🏻👇🏻👇🏻',
                     reply_markup=gen_markup_rep())
        create_request(user_id=user_id, user_name=user_name, command='start')

    except IntegrityError:
        bot.send_photo(message.chat.id, img_url)
        bot.send_message(message.from_user.id, f"Рад снова видеть тебя, {message.from_user.full_name}\n"
                                           f"Используй меню или выбери команду /help, что бы увидеть все доступные команды",
                     reply_markup=gen_markup_rep())
        create_request(user_id=message.from_user.id, user_name=message.from_user.username, command='start')


@bot.message_handler(func=lambda message: message.text == 'Открыть меню')
def run_answer(message:Message):
    bot.send_message(message.from_user.id, random.choice(start_phrases), reply_markup=start_markup_inl())
