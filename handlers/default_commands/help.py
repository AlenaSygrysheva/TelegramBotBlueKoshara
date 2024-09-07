from telebot.types import Message #импортирую модуль сообщения из функций бота
from loader import bot


@bot.message_handler(commands=['help'])
def send_help(message: Message):
    bot.reply_to(message, 'Это меню помощи по командам (づ ᴗ _ᴗ)づ♡ \n'
                          '/start - перезапустить бота\n'
                          '/help вывести справку снова')