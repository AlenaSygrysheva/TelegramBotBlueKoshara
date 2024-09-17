from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def low_or_top_inl():
    top_but = InlineKeyboardButton('Топ-3 клипов 🔥', callback_data='clips_top')
    low_but = InlineKeyboardButton('3 самых низкопросматриваемых клипа 💩', callback_data='clips_low')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(top_but)
    keyboard.row(low_but)
    return keyboard


def top_period_inl():
    all_but = InlineKeyboardButton('За весь период', callback_data='all_top')
    week_but = InlineKeyboardButton('За неделю', callback_data='week_top')
    month_but = InlineKeyboardButton('За месяц', callback_data='month_top')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(week_but)
    keyboard.row(month_but)
    keyboard.row(all_but)

    return keyboard


def period_or_back_top():
    other_period = InlineKeyboardButton('Выбрать другие периоды', callback_data='other_period_top')
    back_to_menu = InlineKeyboardButton('Вернуться в меню', callback_data='back_to_menu')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(other_period)
    keyboard.row(back_to_menu)
    return keyboard


def low_period_inl():
    all_but = InlineKeyboardButton('За весь период', callback_data='all_low')
    week_but = InlineKeyboardButton('За неделю', callback_data='week_low')
    month_but = InlineKeyboardButton('За месяц', callback_data='month_low')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(week_but)
    keyboard.row(month_but)
    keyboard.row(all_but)

    return keyboard


def period_or_back_low():
    other_period = InlineKeyboardButton('Выбрать другие периоды', callback_data='other_period_low')
    back_to_menu = InlineKeyboardButton('Вернуться в меню', callback_data='back_to_menu')

    keyboard = InlineKeyboardMarkup()
    keyboard.row(other_period)
    keyboard.row(back_to_menu)
    return keyboard


