import os
import dotenv
import requests

dotenv.load_dotenv()

API_TOKEN = os.getenv("ballchasing_api")
BASE_URL = "https://ballchasing.com/api/replays"

def fetch_games_by_uploader(uploader_id, count): 
    replays = requests.get(
        BASE_URL,
        headers={"Authorization": API_TOKEN},
        params={"uploader": uploader_id, "count": count},
        timeout=30
    )
    
    replays.raise_for_status()
    return replays.json()

def fetch_replay(replay_id):
    replays = requests.get(
        f"{BASE_URL}/{replay_id}",
        headers={"Authorization": API_TOKEN},
        timeout=5
    )
    
    replays.raise_for_status()
    return replays.json()

def get_player_stats_from_replay(replay):
    
    return replay
