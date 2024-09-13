from telebot.types import KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove


def gen_markup_rep():
    run_button = KeyboardButton(text='Открыть меню')
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(run_button)

    return keyboard


def delite_keyboard():
    return ReplyKeyboardRemove()

