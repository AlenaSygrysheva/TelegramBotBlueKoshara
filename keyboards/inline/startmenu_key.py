from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def start_markup_inl():
    links_but = InlineKeyboardButton(text='Ссылки+', callback_data='links')
    alerts = InlineKeyboardButton(text='Уведомления о стримах', callback_data='alerts')
    last_stream = InlineKeyboardButton(text='Последний стрим', callback_data='last_stream')
    searching = InlineKeyboardButton(text='Поиск стримов/клипов', callback_data='searching')
    history = InlineKeyboardButton(text='История запроов', callback_data='history')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(links_but,alerts)
    keyboard.row(last_stream, searching)
    keyboard.row(history)

    return keyboard
