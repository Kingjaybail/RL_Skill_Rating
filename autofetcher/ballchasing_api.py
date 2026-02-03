import os
import dotenv
import requests

dotenv.load_dotenv()

API_TOKEN = os.getenv("ballchasing_api")
BASE_URL = "https://ballchasing.com/api/replays"

def fetch_games_by_uploader(uploader_id: str, count: int) -> dict:
    r = requests.get(
        BASE_URL,
        headers={"Authorization": API_TOKEN},
        params={"uploader": uploader_id, "count": count},
        timeout=30
    )
    r.raise_for_status()
    return r.json()

def fetch_replay(replay_id: str) -> dict:
    r = requests.get(
        f"{BASE_URL}/{replay_id}",
        headers={"Authorization": API_TOKEN},
        timeout=50
    )
    r.raise_for_status()
    return r.json()

def get_player_stats_from_replay(replay: dict) -> list[dict]:
    team_goals = {
        "blue": replay.get("blue", {}).get("stats", {}).get("core", {}).get("goals", 0),
        "orange": replay.get("orange", {}).get("stats", {}).get("core", {}).get("goals", 0)
    }

    result = []
    for team_color, team in [("blue", replay.get("blue", {})), ("orange", replay.get("orange", {}))]:
        for p in team.get("players", []):
            name = p.get("name")
            stats = p.get("stats", {})
            core = stats.get("core", {})
            boost = stats.get("boost", {})
            movement = stats.get("movement", {})
            positioning = stats.get("positioning", {})
            demo = stats.get("demo", {})

            opp_color = "orange" if team_color == "blue" else "blue"
            win = int(team_goals[team_color] > team_goals[opp_color])

            goals = core.get("goals", 0)
            assists = core.get("assists", 0)
            team_goals_total = team_goals[team_color] or 1
            goal_participation = (goals + assists) / team_goals_total

            result.append({
                "player name": name,
                "win percentage": win * 100,
                "score per game": core.get("score", 0),
                "goals per game": goals,
                "assists per game": assists,
                "saves per game": core.get("saves", 0),
                "shooting percentage": core.get("shooting_percentage", 0),
                "goals conceded while last defender per game": positioning.get("goals_against_while_last_defender", 0),
                "bpm per game": boost.get("bpm", 0),
                "0 boost time per game": boost.get("time_zero_boost", 0),
                "avg boost amount per game": boost.get("avg_amount", 0),
                "amount used while supersonic per game": boost.get("amount_used_while_supersonic", 0),
                "avg speed per game": movement.get("avg_speed", 0),
                "time slow speed per game": movement.get("time_slow_speed", 0),
                "time powerslide per game": movement.get("time_powerslide", 0),
                "demos inflicted per game": demo.get("inflicted", 0),
                "demos taken per game": demo.get("taken", 0),
                "goal_participation": goal_participation
            })

    return result
