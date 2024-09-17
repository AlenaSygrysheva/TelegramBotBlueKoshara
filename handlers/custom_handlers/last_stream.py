from loader import bot
from api.twitch_api_ import get_last_video
from keyboards.inline.startmenu_key import start_markup_inl


@bot.callback_query_handler(func=lambda call: call.data == 'last_stream')
def last_stream_answer(call):
    last_video, video_name = get_last_video()
    img_url = 'https://disk.yandex.ru/i/g5hHvUzsFsf2vQ'
    bot.send_photo(call.from_user.id, img_url)
    bot.send_message(call.from_user.id, f'Самый свежий стрим!\n\n{video_name}:\n{last_video}', reply_markup=start_markup_inl())

