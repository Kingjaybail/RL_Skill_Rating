import json
import ballchasing_api
import fetcher
import mongo_connection
import viewer
import time

id_list = {'jay': '76561198891836645', 'cory': '1e52c2f7e1cf46968900b8b5c9604334', 
            'chayce': '76561198333574832', 'charlie': '92d592a4af704a97b95a573795d75c62',
            'caleb': '1e52c2f7e1cf46968900b8b5c9604334', 'caius': '76561198799394913',
            'logan': '76561199007675525', 'jon': '3201c5a9ce8145c484fe600f20471427',
            'mike': '76561198073032851', 'gavin': '76561198312385517'}

while True:
  fetcher.main()
  
  for name, id in id_list.items():
    data = mongo_connection.fetch_player_data(name)
    player_stats = []
    cnt = 0
    for replay in data:
      for team_color in ["blue", "orange"]:
        team = replay.get(team_color, {})
        for player in team.get("players", []):
          if player.get("id", {}).get("id") == id:
            cnt+=1
            player_stats.append(player)
            
    viewer.plot_player_stat_chart(player_stats, name)
    time.sleep(1.5)
    print(f"{name}'s replays: {cnt}")
    