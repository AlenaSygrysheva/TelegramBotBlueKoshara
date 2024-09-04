from loader import bot
from telebot.types import Message
from keyboards.reply.start_button import gen_markup_rep, delite_keyboard
from keyboards.inline.startmenu_key import start_markup_inl
import random
from config_data.config import start_phrases


@bot.message_handler(commands=['start']) #стартовое сообщение
def start_message(message: Message):
    bot.send_message(message.from_user.id, f"Привет, {message.from_user.full_name}, я телеграмм-бот стримерши Blue Koshara!\n"
                                      f"Жмак, что вы вывести меню действий👇🏻👇🏻👇🏻"
                                      f"\nТы всегда можешь выбрать команду /help, что бы узнать все доступные команды отдельно",
                     reply_markup=gen_markup_rep())


@bot.message_handler(func=lambda message: message.text == 'Открыть меню')
def run_answer(message:Message):
    bot.send_message(message.from_user.id, random.choice(start_phrases), reply_markup=start_markup_inl())
    bot.send_message(message.from_user.id, text=' ', reply_markup=delite_keyboard())



