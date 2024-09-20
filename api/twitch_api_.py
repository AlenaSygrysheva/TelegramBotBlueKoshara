
import random
import requests
from config_data.config import *
import json
from logging import log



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


def get_stream_link():
    stream_link_request = requests.get(f"https://api.twitch.tv/helix/users?login={streamer_name}", headers=headers)
    if stream_link_request.status_code == 200:
        stream_link = f'https://www.twitch.tv/{streamer_name}'
        return stream_link
    else:
        print('Что-то пошло не так!')


def get_last_video():
    last_video_request = requests.get(f'https://api.twitch.tv/helix/videos?user_id={get_streamer_id()}&first=1', headers=headers)
    if last_video_request.status_code == 200:
        last_video_json = json.loads(last_video_request.text)
        last_video = last_video_json['data'][0]['url']
        video_name = last_video_json['data'][0]['title']
        return last_video, video_name

    else:
        print("Что-то пошло не так")



def get_top_video(period, started_at):
    top_video_request = requests.get(f'https://api.twitch.tv/helix/clips?broadcaster_id={get_streamer_id()}'
                                     f'&first=3&sort=views&period={period}&started_at={started_at}', headers=headers)
    top_video_json =json.loads(top_video_request.text)
    print(top_video_json)
    if len(top_video_json['data']) == 3:
        return top_video_json['data'][0]['url'], top_video_json['data'][1]['url'], top_video_json['data'][2]['url']
    if len(top_video_json['data']) == 2:
        top_3 = random.choice(clips_not_found)
        return top_video_json['data'][0]['url'], top_video_json['data'][1]['url'], top_3
    if len(top_video_json['data']) == 1:
        top_3 = random.choice(clips_not_found)
        top_2 = random.choice(clips_not_found)
        return top_video_json['data'][0]['url'], top_2, top_3
    if len(top_video_json['data']) == 0:
        top_1 = random.choice(clips_not_found)
        top_2 = random.choice(clips_not_found)
        top_3 = random.choice(clips_not_found)
        return top_1, top_2, top_3


def get_top_all(period):
    top_video_request = requests.get(f'https://api.twitch.tv/helix/clips?broadcaster_id={get_streamer_id()}'
                                     f'&first=3&sort=views&period={period}', headers=headers)
    top_video_json = json.loads(top_video_request.text)
    return top_video_json['data'][0]['url'], top_video_json['data'][1]['url'], top_video_json['data'][2]['url']


def get_low_video(period, started_at):
    low_video_request = requests.get(f'https://api.twitch.tv/helix/clips?broadcaster_id={get_streamer_id()}'
                                     f'&sort=views&period={period}&started_at={started_at}', headers=headers)
    low_video_json = json.loads(low_video_request.text)
    if len(low_video_json['data']) >= 3:
        return low_video_json['data'][-1]['url'], low_video_json['data'][-2]['url'], low_video_json['data'][-3]['url']
    if len(low_video_json['data']) == 2:
        low_3 = random.choice(clips_not_found)
        return low_video_json['data'][-1]['url'], low_video_json['data'][-2]['url'], low_3
    if len(low_video_json['data']) == 1:
        low_3 = random.choice(clips_not_found)
        low_2 = random.choice(clips_not_found)
        return low_video_json['data'][-1]['url'], low_2, low_3
    if len(low_video_json['data']) == 0:
        low_1 = random.choice(clips_not_found)
        low_2 = random.choice(clips_not_found)
        low_3 = random.choice(clips_not_found)
        return low_1, low_2, low_3


def get_low_all(period):
    low_video_request = requests.get(f'https://api.twitch.tv/helix/clips?broadcaster_id={get_streamer_id()}'
                                     f'&first=3&sort=views&period={period}', headers=headers)
    low_video_json = json.loads(low_video_request.text)
    return low_video_json['data'][-1]['url'], low_video_json['data'][-2]['url'], low_video_json['data'][-3]['url']


def check_stream_status():
    streamer_info_request = requests.get(f'https://api.twitch.tv/helix/streams?user_login={streamer_name}', headers=headers, timeout=60)
    if streamer_info_request.status_code == 200:
        streamer_info_json = json.loads(streamer_info_request.text)
        print(streamer_info_json)
        try:
            online = streamer_info_json['data'][0]['type']
            return online
        except Exception:
            return None

    else:
        print('не удалось определить статус стрима')


headers = {"Client-ID": twitch_id, "Authorization": f"Bearer {get_twitch_token()}"}