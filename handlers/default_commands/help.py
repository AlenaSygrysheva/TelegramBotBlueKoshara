from telebot.types import Message #импортирую модуль сообщения из функций бота
from loader import bot
from handlers.default_commands.history import create_request


@bot.message_handler(commands=['help'])
def send_help(message: Message):
    bot.reply_to(message, 'Это меню помощи по командам (づ ᴗ _ᴗ)づ♡ \n'
                          '/start - перезапустить бота\n'
                          '/alerts - подписка или отписка от автоматических уведомлений о начале стрима\n'
                          '/last_stream - самый свежий стрим\n'
                          '/clips_top - топ-3 популярных клипов\n'
                          '/clips_low - 3 самых непопулярных клипа\n'
                          '/history - посмотреть общую историю запросов\n'
                          '/help вывести справку снова')
    create_request(user_id=message.from_user.id, user_name=message.from_user.username, command='help')


@bot.message_handler(func=lambda message: not message.text.startswith('/'))
def input_handler(message):
    bot.send_message(message.from_user.id, 'Извини, я не имею функции понимания из текста.\n'
                                           'Воспользуйся командой \n/start для открытия меню \n'
                                           'или \n/help для получения информации по командам!')