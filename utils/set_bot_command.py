from telebot.types import BotCommand
from config_data.config import default_command


def set_default_command(bot):
    bot.set_my_commands(
        [BotCommand(*i) for i in default_command]
    )
