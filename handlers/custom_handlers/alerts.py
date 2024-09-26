from loader import bot
from models.user_models import *
from keyboards.inline.startmenu_key import start_markup_inl
from keyboards.inline.alerts import sub_or_not, alerts_inl
from api.twitch_api_ import check_stream_status, get_stream_link
import threading
import time
from config_data.config import streamer_name
from handlers.default_commands.history import create_request


def run_check_stream():
    stream_started = False
    while True:
        online = check_stream_status()
        if online == 'live':
            if not stream_started:
                for user in User.select().where(User.subscribe==True):
                    bot.send_message(user.user_id,  f'Началась трансляция {streamer_name}!'
                                                       f' Смотри тут 👇🏻\n{get_stream_link()}')
                stream_started = True
        else:
            stream_started = False
        time.sleep(60)


thread = threading.Thread(target=run_check_stream)
thread.start()



@bot.message_handler(commands=['sub'])
def sub_handler_command(message):
    user_id = message.from_user.id
    user = User.get(User.user_id == user_id)
    if user.subscribe == False:
        user.subscribe = True
        user.save()
        bot.send_message(message.from_user.id, 'Вы успешно подписаны на автоматические уведомления о начале трансляции!',
                         reply_markup=start_markup_inl())
    else:
        bot.send_message(message.from_user.id, 'Вы уже пописаны!', reply_markup=start_markup_inl())
    create_request(user_id=user_id, user_name=message.from_user.username, command='sub')


@bot.message_handler(commands=['cancel_sub'])
def cancel_handler_command(message):
    user_id = message.from_user.id
    user = User.get(User.user_id == user_id)
    if user.subscribe == True:
        user.subscribe = False
        user.save()
        bot.send_message(message.from_user.id, 'Вы успешно отписались от автоматических уведомлений о начале трансляции!',
                         reply_markup=start_markup_inl())
    else:
        bot.send_message(message.from_user.id, 'Вы не подписаны! Подписаться?', reply_markup=sub_or_not())
    create_request(user_id=user_id, user_name=message.from_user.username, command='cancel_sub')


@bot.message_handler(commands=['alerts'])
def alerts_command_message(message):
    bot.send_message(message.from_user.id, 'Какие действия совершаем с подпиской?', reply_markup=alerts_inl())
    create_request(user_id=message.from_user.id, user_name=message.from_user.username, command='alerts')


@bot.callback_query_handler(func=lambda call: call.data =='alerts')
def alerts_handler(call):
    bot.send_message(call.from_user.id, 'Какие действия совершаем с подпиской?', reply_markup=alerts_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='alerts')



@bot.callback_query_handler(func=lambda call: call.data=='subscribe')
def sub_handler(call):
    user_id = call.from_user.id
    user = User.get(User.user_id == user_id)
    if user.subscribe == False:
        user.subscribe = True
        user.save()
        bot.send_message(call.from_user.id, 'Вы успешно подписаны на автоматические уведомления о начале трансляции!',
                         reply_markup=start_markup_inl())
    else:
        bot.send_message(call.from_user.id, 'Вы уже пописаны!', reply_markup=start_markup_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='subscribe')


@bot.callback_query_handler(func=lambda call: call.data=='cancel_subscribe')
def cancel_sub_handler(call):
    user_id = call.from_user.id
    user = User.get(User.user_id == user_id)
    if user.subscribe == True:
        user.subscribe = False
        user.save()
        bot.send_message(call.from_user.id, 'Вы успешно отписались от автоматических уведомлений о начале трансляции!',
                         reply_markup=start_markup_inl())
    else:
        bot.send_message(call.from_user.id, 'Вы не подписаны! Подписаться?', reply_markup=sub_or_not())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='cancel_subscribe')


@bot.callback_query_handler(func=lambda call: call.data=='yes')
def sub_yes(call):
    user_id = call.from_user.id
    user = User.get(User.user_id == user_id)
    if user.subscribe == False:
        user.subscribe = True
        user.save()
        bot.send_message(call.from_user.id, 'Вы успешно подписаны на автоматические уведомления о начале трансляции!',
                         reply_markup=start_markup_inl())
    else:
        bot.send_message(call.from_user.id, 'Вы уже пописаны!', reply_markup=start_markup_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='subscribe')


@bot.callback_query_handler(func=lambda call: call.data=='back_to_start_menu')
def sub_back_to_menu(call):
    bot.send_message(call.from_user.id, '', reply_markup=start_markup_inl())


