from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def links_but_inl():
    tg_link = InlineKeyboardButton(text='Телеграмм-канал', callback_data='tg')
    twitch_link = InlineKeyboardButton(text='Твитч', callback_data='twitch')
    youtube_link = InlineKeyboardButton(text='Youtube', callback_data='youtube')
    steam_link = InlineKeyboardButton(text='Steam', callback_data='steam')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(tg_link)
    keyboard.row(twitch_link)
    keyboard.row(youtube_link)
    keyboard.row(steam_link)

    return keyboard


def links_or_back_inl():
    other_link = InlineKeyboardButton(text='Другие ссылки', callback_data='other_links')
    back_but = InlineKeyboardButton(text='Назад к меню', callback_data='back_to_menu')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(other_link)
    keyboard.row(back_but)

    return keyboard

