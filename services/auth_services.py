import requests
import config
import time

token_data = {
    "access_token": None,
    "expires_at": 0
}

def get_token():
    global token_data

    # Si el token sigue siendo válido → lo usamos
    if token_data["access_token"] and time.time() < token_data["expires_at"]:
        return token_data["access_token"]

    # Si no → pedimos uno nuevo
    url = "https://id.twitch.tv/oauth2/token"

    params = {
        "client_id": config.CLIENT_ID,
        "client_secret": config.CLIENT_SECRET,
        "grant_type": "client_credentials"
    }

    res = requests.post(url, params=params).json()

    token_data["access_token"] = res["access_token"]
    token_data["expires_at"] = time.time() + res["expires_in"] - 60  # margen

    return token_data["access_token"]