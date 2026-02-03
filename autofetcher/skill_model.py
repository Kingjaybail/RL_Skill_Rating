import pandas as pd

def build_player_averages(df: pd.DataFrame) -> pd.DataFrame:
    game_counts = df.groupby("player name").size().reset_index(name="games played")
    data_selected = df.groupby("player name", as_index=False).mean(numeric_only=True)
    return pd.merge(data_selected, game_counts, on="player name")

def compute_skill_score(data_selected: pd.DataFrame, k: int = 8) -> pd.DataFrame:
    win_shrunk = (data_selected["win percentage"] * data_selected["games played"] + 50 * k) / (data_selected["games played"] + k)

    data_selected = data_selected.copy()
    data_selected["skill_score"] = (
        (win_shrunk * 12) +
        (data_selected["score per game"] * 12) +
        (data_selected["goals per game"] * 18) +
        (data_selected["assists per game"] * 12) +
        (data_selected["saves per game"] * 14) +
        (data_selected["shooting percentage"] * 10) +
        (data_selected["goals conceded while last defender per game"] * -6) -
        (data_selected["bpm per game"] * 0.04) -
        (data_selected["0 boost time per game"] * 0.08) +
        (data_selected["avg boost amount per game"] * 6) +
        (data_selected["amount used while supersonic per game"] * -1.5) +
        (data_selected["avg speed per game"] * 1.5) +
        (data_selected["time slow speed per game"] * -2.5) +
        (data_selected["time powerslide per game"] * 1.0) +
        (data_selected["demos inflicted per game"] * 6) +
        (data_selected["demos taken per game"] * -6) +
        (data_selected["goal_participation"] * 22)
    ) / 10000

    return data_selected

def rank_players(data_selected: pd.DataFrame) -> pd.DataFrame:
    skill_rating = data_selected[["player name", "skill_score", "games played"]].sort_values("skill_score", ascending=False)
    skill_rating = skill_rating.reset_index(drop=True)
    skill_rating["rank"] = range(1, len(skill_rating) + 1)
    return skill_rating
