from loader import bot
from keyboards.inline.links_key import links_but_inl, links_or_back_inl
from keyboards.inline.startmenu_key import start_markup_inl
from config_data.config import start_phrases
import random
from handlers.default_commands.history import create_request


@bot.callback_query_handler(func=lambda call: call.data == 'links')
def links_answer(call):
    bot.send_message(call.from_user.id, 'Выбери нужную тебе ссылку!(˶˃ ᵕ ˂˶)', reply_markup=links_but_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='links')


@bot.callback_query_handler(func=lambda call: call.data == 'tg')
def tg_answer(call):
    bot.send_message(call.from_user.id, 'Tg-канал для новостей о стримах и поболтать:'
                                        '\nhttps://t.me/bluekoshara', reply_markup=links_or_back_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='tg')


@bot.callback_query_handler(func=lambda call: call.data == 'twitch')
def twitch_answer(call):
    bot.send_message(call.from_user.id, 'Twitch - канал:'
                                        '\nhttps://www.twitch.tv/blue_koshara', reply_markup=links_or_back_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='twitch')


@bot.callback_query_handler(func=lambda call: call.data == 'youtube')
def youtube_answer(call):
    bot.send_message(call.from_user.id, 'YouTube - канал:'
                                        '\nhttps://www.youtube.com/@blue_koshara', reply_markup=links_or_back_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='youtube')


@bot.callback_query_handler(func=lambda call: call.data == 'steam')
def steam_answer(call):
    bot.send_message(call.from_user.id, 'Steam-профиль - канал:'
                                        '\nhttps://steamcommunity.com/id/Blue_Koshara/', reply_markup=links_or_back_inl())
    create_request(user_id=call.from_user.id, user_name=call.from_user.username, command='steam')


@bot.callback_query_handler(func=lambda call: call.data == 'back_to_menu')
def back_menu__answer(call):
    bot.send_message(call.from_user.id, random.choice(start_phrases), reply_markup=start_markup_inl())


@bot.callback_query_handler(func=lambda call: call.data == 'other_links')
def other_links_answer(call):
    bot.send_message(call.from_user.id, 'Какая еще ссылка нужна?', reply_markup=links_but_inl())






