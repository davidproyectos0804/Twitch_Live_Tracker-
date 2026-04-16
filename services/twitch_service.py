import requests
import config
from services.auth_services import get_token

def get_streams(names):
    token = get_token()

    headers = {
        "Client-ID": config.CLIENT_ID,
        "Authorization": f"Bearer {token}"
    }

    # STREAMS
    stream_url = "https://api.twitch.tv/helix/streams"
    params = [("user_login", name) for name in names]

    stream_res = requests.get(stream_url, headers=headers, params=params).json()
    live = {s["user_login"]: s for s in stream_res.get("data", [])}

    # USERS (avatar + url canal)
    user_url = "https://api.twitch.tv/helix/users"
    params = [("login", name) for name in names]

    user_res = requests.get(user_url, headers=headers, params=params).json()

    users = {}
    for u in user_res.get("data", []):
        users[u["login"]] = {
            "avatar": u["profile_image_url"],
            "url": f"https://www.twitch.tv/{u['login']}"
        }

    # RESULTADO FINAL
    result = []

    for name in names:
        stream = live.get(name)

        result.append({
            "name": name,
            "live": stream is not None,
            "game": stream["game_name"] if stream else None,
            "avatar": users.get(name, {}).get("avatar"),
            "url": users.get(name, {}).get("url")
        })

    return result