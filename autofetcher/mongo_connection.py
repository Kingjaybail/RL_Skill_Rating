import json
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from pymongo.errors import PyMongoError
import os, dotenv

dotenv.load_dotenv()

uri = os.getenv("mongo_uri") 

client = MongoClient(uri, server_api=ServerApi("1"))

db = client["rlstats"]
players_col = db["players"]

def ensure_indexes():
    players_col.create_index("username", unique=True)
    players_col.create_index([("_id", 1), ("replays.id", 1)])

def insert_players(id_dict):
    for username, steam_id in id_dict.items():
        players_col.update_one(
            {"_id": steam_id},
            {"$set": {"username": username}, "$setOnInsert": {"replays": []}},
            upsert=True,
        )

def insert_replay(replay, player_id, username):
    replay_id = replay.get("id")
    if not replay_id:
        return

    players_col.update_one(
        {"_id": player_id},
        {"$set": {"username": username}, "$setOnInsert": {"replays": []}},
        upsert=True,
    )

    timestamp = replay.get("date", "")

    already = players_col.find_one(
        {"_id": player_id, "replays.id": replay_id},
        {"_id": 1},
    )
    
    if already:
        print(f"Replay already exists skipping: {replay_id}")
        return

    replay_entry = {
        "id": replay_id,
        "date": timestamp,
        "raw": replay,  
    }

    players_col.update_one(
        {"_id": player_id},
        {"$push": {"replays": replay_entry}},
    )

    print(f"Inserted replay {replay_id} for player {username}")

def fetch_player_data(username):
    doc = players_col.find_one(
        {"username": username},
        {"_id": 0, "replays.raw": 1},
    )

    replays = doc.get("replays", []) if doc else []
    raws = []
    for r in replays:
        if "raw" in r:
            raws.append(r["raw"])

    return raws