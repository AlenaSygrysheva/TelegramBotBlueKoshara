from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def alerts_inl():
    subscribe = InlineKeyboardButton(text='Подписаться на уведомления', callback_data='subscribe')
    cancel_subscribe = InlineKeyboardButton(text='Убрать уведомления', callback_data='cancel_subscribe')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(subscribe)
    keyboard.row(cancel_subscribe)

    return keyboard


def sub_or_not():
    yes = InlineKeyboardButton(text='Подписаться!', callback_data='yes')
    back_to_start_menu = InlineKeyboardButton(text='Назад в меню', callback_data='back_to_start_menu')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(yes)
    keyboard.row(back_to_start_menu)

    return keyboard



