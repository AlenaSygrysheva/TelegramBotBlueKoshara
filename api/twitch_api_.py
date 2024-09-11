import requests
from config_data.config import *
import json
from logging import log
from loader import bot


def get_twitch_token():
    try:
        response = requests.post(
            f"https://id.twitch.tv/oauth2/token?client_id={twitch_id}&client_secret={twitch_key}&grant_type=client_credentials")
        return (response.json())["access_token"]
    except Exception as exc:
        log.logger.exception(f"Ошибка в функции get_twitch_token: {exc}")
        return None


def get_streamer_id():
    streamer_info_request = requests.get(f"https://api.twitch.tv/helix/users?login={streamer_name}", headers=headers)
    if streamer_info_request.status_code == 200:
        streamer_info_json = json.loads(streamer_info_request.text)
        return streamer_info_json['data'][0]['id']
    else:
        print('Что-то пошло не так!')


def get_last_video():
    last_video_request = requests.get(f'https://api.twitch.tv/helix/videos?user_id={get_streamer_id()}&first=1', headers=headers)
    if last_video_request.status_code == 200:
        last_video_json = json.loads(last_video_request.text)
        print(last_video_json)
        last_video = last_video_json['data'][0]['url']
        video_name = last_video_json['data'][0]['title']
        return last_video, video_name

    else:
        print("Что-то пошло не так")



headers = {"Client-ID": twitch_id, "Authorization": f"Bearer {get_twitch_token()}"}

# print(get_last_video())