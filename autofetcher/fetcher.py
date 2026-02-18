import time
import json
from ballchasing_api import fetch_games_by_uploader, fetch_replay, get_player_stats_from_replay
import mongo_connection

def main():
    id_list = {'jay': '76561198891836645', 'cory': '76561198990444917', 
            'chayce': '76561198333574832', 'charlie': '76561199849727146',
            'caleb': '76561199538145896', 'caius': '76561198799394913',
            'logan': '76561199007675525', 'jon': '76561199084618695',
            'mike': '76561198073032851', 'gavin': '76561198312385517'}
    
    

    
    for name, id in id_list.items():
        UPLOADER_ID = id_list[name]
        
        COUNT = 200
        
        data = fetch_games_by_uploader(UPLOADER_ID, COUNT)

        all_player_stats = []
        for game in data["list"]:
            replay = fetch_replay(game["id"])
            all_player_stats.extend(get_player_stats_from_replay(replay))
            print(f"fetching: {game['id']}")
            
            data = mongo_connection.insert_replay(replay, UPLOADER_ID, name)
            
            time.sleep(1.5)
            
# main()