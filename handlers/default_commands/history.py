from loader import bot
from models.user_models import RequestHistory, User

format = '%Y-%m-%d %H:%M:%S'


def create_request(user_id, user_name, command):
    if command == 'start':
        text = 'Запуск или перезапуск бота'
    elif command == 'alerts':
        text = 'Оповещения о стримах'
    elif command == 'sub' or command == 'subscribe':
        text = 'Подписка на уведомления!'
    elif command == 'cancel_sub' or command == 'cancel_subscribe':
        text = 'Отписка от уведомлений!'
    elif command == 'last_stream':
        text = 'Получен самый свежий стрим'
    elif command == 'clip_search':
        text = 'Открыт поиск клипов'
    elif command == 'clips_top':
        text = 'Поиск топ-3 клипов'
    elif command == 'week_top':
        text = 'Поиск топ-3 клипов за неделю'
    elif command == 'month_top':
        text = 'Поиск топ-3 клипов за месяц'
    elif command == 'all_top':
        text = 'Поиск топ-3 клипов за весь прериод'
    elif command == 'clips_low':
        text = 'Поиск 3 самых непопулярных клипов'
    elif command == 'week_low':
        text = 'Поиск 3 самых непопулярных клипов за неделю'
    elif command == 'month_low':
        text = 'Поиск 3 самых непопулярных клипов за месяц'
    elif command == 'all_low':
        text = 'Поиск 3 самых непопулярных клипов за весь прииод'
    elif command == 'links':
        text = 'Открыто меню ссылок'
    elif command == 'tg':
        text = 'Получена ссылка на телеграмм'
    elif command == 'twitch':
        text = 'Получена ссылка на твитч-канал'
    elif command == 'youtube':
        text = 'Получена ссылка на youtube'
    elif command == 'steam':
        text = 'Получена ссылка на стим'
    elif command == 'help':
        text = 'Запрошено меню помощи'


    existing_request = RequestHistory.select().where(RequestHistory.user == user_id).order_by(RequestHistory.req_time.asc())
    if existing_request.count() >= 15:
        oldest_request = existing_request.get()
        oldest_request.delete_instance()

    user_id = user_id
    user_name = user_name

    RequestHistory.create(
        user_id=user_id,
        user_name=user_name,
        req_command=text
    )


@bot.message_handler(commands=['history'])
def history_command_handler(message):
    user = User.get(User.user_id == message.from_user.id)
    history = user.request_history.order_by(RequestHistory.req_time.desc())
    text = ''
    for elem in history:
        text += f'⬇️➕{elem.req_time.strftime(format)}: {elem.req_command}\n\n'
    bot.send_message(message.from_user.id, f'Твоя история запросов:\n {text}')


@bot.callback_query_handler(func=lambda call: call.data == 'history')
def history_handler(call):
    user = User.get(User.user_id == call.from_user.id)
    history = user.request_history.order_by(RequestHistory.req_time.desc())
    text = ''
    for elem in history:
        text += f'⬇️➕{elem.req_time.strftime(format)}: {elem.req_command}\n\n'
    bot.send_message(call.from_user.id, f'Твоя история запросов:\n\n{text}')