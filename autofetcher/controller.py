import pandas as pd
import time
from ballchasing_api import fetch_games_by_uploader, fetch_replay, get_player_stats_from_replay
from skill_model import build_player_averages, compute_skill_score, rank_players

id_list = {'jay': '76561198891836645', 'cory': '76561198990444917'}

UPLOADER_ID = id_list['jay']
COUNT = 5

data = fetch_games_by_uploader(UPLOADER_ID, COUNT)

all_player_stats = []
for game in data["list"]:
    replay = fetch_replay(game["id"])
    all_player_stats.extend(get_player_stats_from_replay(replay))
    print(f"fetched: {game['id']}")
    time.sleep(1.5)

df = pd.DataFrame(all_player_stats)

data_selected = build_player_averages(df)
data_selected = compute_skill_score(data_selected, k=8)
skill_rating = rank_players(data_selected)

for _, row in skill_rating.iterrows():
    print(f"{row['player name']} (Rank: {row['rank']}) - Skill Score: {row['skill_score']:.5f} - games played: {row['games played']}")
