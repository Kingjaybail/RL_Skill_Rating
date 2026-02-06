import json
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from pymongo.errors import PyMongoError

uri = "mongodb+srv://admin:defnotadmin@rlstats.l2bvuxr.mongodb.net/?appName=rlstats"

client = MongoClient(uri, server_api=ServerApi("1"))

db = client["rlstats"]
players_col = db["players"]

def ensure_indexes():
    players_col.create_index("username", unique=True)
    players_col.create_index([("_id", 1), ("replays.id", 1)])

def insert_players(id_dict: dict[str, str]):
    for username, steam_id in id_dict.items():
        players_col.update_one(
            {"_id": steam_id},
            {"$set": {"username": username}, "$setOnInsert": {"replays": []}},
            upsert=True,
        )

def insert_replay(replay: dict, player_id: str, username: str):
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
    if not doc:
        return []

    return [r["raw"] for r in doc.get("replays", []) if "raw" in r]

def wipe_all_replays():
    players_col.update_many({}, {"$set": {"replays": []}})

def drop_players_collection():
    players_col.drop()
