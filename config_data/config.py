import os
from dotenv import find_dotenv, load_dotenv
from database.telebot_database import path_directory


if not find_dotenv():
    exit('Переменные окружения не загружены, не найден файл .env')
else:
    load_dotenv()


BOT_TOKEN = os.getenv('BOT_TOKEN')
twitch_id = os.getenv('TWITCH_CLIENT_ID')
twitch_key = os.getenv('TWITCH_CLIENT_TOKEN')
streamer_name = os.getenv('STREAMER')
DB_PATH = os.path.join(path_directory, 'kosharas_bot_database.db')


default_command = (
    ('start', 'Запустить или перезапустить бота'),
    ('help', 'Показать справку по всем командам'),
    ('alerts', 'Настроить уведомления о стримах'),
    ('last_stream', 'Самый свежий стрим'),
    ('sub', 'Подписаться на уведомление о стримах'),
    ('cancel_sub', 'Отписаться от уведомлений о стримах'),
    ('clips_top', 'Показать топ-3 самых просматриваемых клипов'),
    ('clips_low', 'Показать 3 самых малопросматриваемый клипов'),
    ('history', 'История последних запросов всех пользователей')

)


start_phrases = ['Что я могу тебе предложить?', 'Куда жмем сейчас?', 'Просто нажми тудой, кудой надо', 'Выбери нужное']
clips_not_found = ['Упс! А клипа-то нет!', 'Ой, кажется найти ничего не удалось!', 'А клипца-то не создано!', 'Контента нет!']