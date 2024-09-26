from loader import bot
from keyboards.inline.period_keyboard import top_period_inl, period_or_back_top, period_or_back_low, low_or_top_inl, low_period_inl
from api.twitch_api_ import get_top_video, get_top_all, get_low_video, get_low_all
import datetime
from handlers.default_commands.history import create_request



@bot.callback_query_handler(func=lambda call: call.data == 'clips_search')
def low_or_top_handlers(call):
    bot.send_message(call.from_user.id, 'Выберите нужную категорию:', reply_markup=low_or_top_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='clip_search')



@bot.message_handler(commands=['clips_top'])
def command_top_handler(message):
    bot.send_message(message.from_user.id, 'За какой период ищем топ клипы?', reply_markup=top_period_inl())
    create_request(user_id=message.from_user.id, user_name=message.from_user.username, command='clip_search')


@bot.callback_query_handler(func=lambda call: call.data == 'clips_top')
def clip_top_handler(call):
    bot.send_message(call.from_user.id, 'За какой период вывести топ-3 клипов?', reply_markup=top_period_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='clips_top')


@bot.callback_query_handler(func=lambda call: call.data == 'week_top')
def week_top(call):
    week_ago = datetime.datetime.now() - datetime.timedelta(days=7)
    week_ago_str = week_ago.isoformat() + 'Z'    #преобразует дату в ISO 8601 формат, который требуется API Twitch.

    top_1, top_2, top_3 = get_top_video('week', week_ago_str)
    bot.send_message(call.from_user.id, f'Топ-3 клипов за неделю:'
                                        f'\n💙1️⃣{top_1}\n\n💙2️⃣{top_2}\n\n💙3️⃣{top_3}',
                     reply_markup=period_or_back_top())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='week_top')


@bot.callback_query_handler(func=lambda call: call.data == 'month_top')
def month_top(call):
    month_ago = datetime.datetime.now() - datetime.timedelta(days=30)
    month_ago_str = month_ago.isoformat() + 'Z'

    top_1, top_2, top_3 = get_top_video('month', month_ago_str)
    bot.send_message(call.from_user.id, f'Топ-3 клипов за месяц:'
                                        f'\n💙1️⃣{top_1}\n\n💙2️⃣{top_2}\n\n💙3️⃣{top_3}',
                     reply_markup=period_or_back_top())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='month_top')


@bot.callback_query_handler(func=lambda call: call.data == 'all_top')
def all_top(call):
    top_1, top_2, top_3 = get_top_all('all')
    bot.send_message(call.from_user.id, f'Топ-3 клипов за все время:'
                                        f'\n💙1️⃣{top_1}\n\n💙2️⃣{top_2}\n\n💙3️⃣{top_3}',
                     reply_markup=period_or_back_top())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='all_top')


@bot.callback_query_handler(func=lambda call: call.data == 'other_period_top')
def other_period_top_handler(call):
    bot.send_message(call.from_user.id, 'За какой период теперь нужны клипы?', reply_markup=top_period_inl())





@bot.message_handler(commands=['clips_low'])
def command_low_handler(message):
    bot.send_message(message.from_user.id, 'За какой период ищем не популярные клипы?', reply_markup=low_period_inl())
    create_request(user_id=message.from_user.id, user_name=message.from_user.username, command='clips_low')


@bot.callback_query_handler(func=lambda call: call.data == 'clips_low')
def clips_low_handler(call):
    bot.send_message(call.from_user.id, 'За какой период вывести 3 самых непопулярных клипов?', reply_markup=low_period_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='clips_low')


@bot.callback_query_handler(func=lambda call: call.data == 'week_low')
def week_low(call):
    week_ago = datetime.datetime.now() - datetime.timedelta(days=7)
    week_ago_str = week_ago.isoformat() + 'Z'

    low_1, low_2, low_3 = get_low_video('week', week_ago_str)
    bot.send_message(call.from_user.id, f'Самые не просматриваемые клипы за неделю:\n💩{low_1}\n\n💩{low_2}\n\n💩{low_3}',
                     reply_markup=period_or_back_low())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='week_low')


@bot.callback_query_handler(func=lambda call: call.data == 'month_low')
def week_low(call):
    week_ago = datetime.datetime.now() - datetime.timedelta(days=30)
    week_ago_str = week_ago.isoformat() + 'Z'

    low_1, low_2, low_3 = get_low_video('month', week_ago_str)
    bot.send_message(call.from_user.id, f'Самые не просматриваемые клипы за месяц:'
                                        f'\n💩{low_1}\n\n💩{low_2}\n\n💩{low_3}',
                     reply_markup=period_or_back_low())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='month_low')


@bot.callback_query_handler(func=lambda call: call.data == 'all_low')
def all_low(call):
    low_1, low_2, low_3 = get_low_all('all')
    bot.send_message(call.from_user.id, f'Самые низкопросматриваемые клипы за все время:'
                                        f'\n💩{low_1}\n\n💩{low_2}\n\n💩{low_3}',
                     reply_markup=period_or_back_low())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='all_low')


@bot.callback_query_handler(func=lambda call: call.data == 'other_period_low')
def other_period_low_handler(call):
    bot.send_message(call.from_user.id, 'За какой период теперь нужны клипы?', reply_markup=low_period_inl())
