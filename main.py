from loader import bot
from utils.set_bot_command import set_default_command
# from telebot.custom_filters import StateFilter
import handlers


if __name__ == "__main__":
    set_default_command(bot)
    # bot.add_custom_filter(StateFilter(bot))
    bot.infinity_polling()


