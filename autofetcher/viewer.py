import pandas as pd
import sheetswriter

def flatten_stats(player_dict):
    flat = {}
    stats = player_dict.get("stats", {})
    for section, section_data in stats.items():
        for key, value in section_data.items():
            flat[f"{section}_{key}"] = value
    return flat

def plot_player_stat_chart(stat_objects: list[dict], player_name: str):
    stat_rows = [flatten_stats(p) for p in stat_objects]
    df = pd.DataFrame(stat_rows)

    df_numeric = df.select_dtypes(include="number")


    averages = df_numeric.mean(numeric_only=True).round(2)

    sheetswriter.write_player_row(player_name, averages)

    stat_list = list(averages.items())
    print(f"Stats for {player_name} written to Google Sheet")

    if not stat_list:
        print(player_name, stat_list)

    return stat_list
