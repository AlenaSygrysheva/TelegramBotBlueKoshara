from loader import bot
from utils.set_bot_command import set_default_command
# from telebot.custom_filters import StateFilter
import handlers
from models.user_models import *


if __name__ == "__main__":
    set_default_command(bot)
    db.create_tables([User, RequestHistory])
    # bot.add_custom_filter(StateFilter(bot))
    bot.infinity_polling()


