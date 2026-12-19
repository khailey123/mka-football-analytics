#!/usr/bin/env python3
"""MKA Football Analytics engine (YPP, Success Rate, Explosive Rate, Conversions, Player Production)."""
import json
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"


def is_successful(row) -> bool:
    if row["result"] in ("Touchdown", "First Down"):
        return True
    yds = row["yards_gained"]
    if row["down"] == 1:
        return yds >= row["distance"] * 0.4
    if row["down"] == 2:
        return yds >= row["distance"] * 0.6
    return yds >= row["distance"]


def is_explosive(row) -> bool:
    return (row["play_type"] == "Run" and row["yards_gained"] >= 10) or (
        row["play_type"] == "Pass" and row["yards_gained"] >= 20
    )


def summarize_team(plays: pd.DataFrame, team: str) -> dict:
    team_plays = plays[plays["offense"] == team]
    scrimmage = team_plays[~team_plays["play_type"].isin(["Penalty", "Field Goal"])]
    total_plays = len(scrimmage)
    total_yards = int(scrimmage["yards_gained"].sum()) if total_plays else 0
    runs = scrimmage[scrimmage["play_type"] == "Run"]
    passes = scrimmage[scrimmage["play_type"] == "Pass"]
    third = team_plays[team_plays["down"] == 3]
    fourth = team_plays[team_plays["down"] == 4]
    successes = int(scrimmage.apply(is_successful, axis=1).sum()) if total_plays else 0
    explosives = int(scrimmage.apply(is_explosive, axis=1).sum()) if total_plays else 0
    return {
        "plays": total_plays,
        "yards": total_yards,
        "yards_per_play": round(total_yards / total_plays, 2) if total_plays else 0.0,
        "run_plays": len(runs),
        "run_yards": int(runs["yards_gained"].sum()) if len(runs) else 0,
        "pass_plays": len(passes),
        "pass_yards": int(passes["yards_gained"].sum()) if len(passes) else 0,
        "success_rate_pct": round(100.0 * successes / total_plays, 1) if total_plays else 0.0,
        "explosive_rate_pct": round(100.0 * explosives / total_plays, 1) if total_plays else 0.0,
        "third_down": f"{int(third['result'].isin(['First Down', 'Touchdown']).sum())}/{len(third)}",
        "fourth_down": f"{int(fourth['result'].isin(['First Down', 'Touchdown']).sum())}/{len(fourth)}",
        "turnovers": int((team_plays["turnover"].astype(str).str.lower() == "true").sum()),
        "points": int(team_plays["points"].sum()),
    }


def main():
    games = pd.read_csv(DATA_DIR / "example_football_games_NOT_REAL.csv")
    plays = pd.read_csv(DATA_DIR / "example_football_plays_NOT_REAL.csv")
    print("WARNING: Running on SYNTHETIC EXAMPLE DATA (NOT REAL MKA FOOTBALL GAMES).")
    report = {
        "is_real_data": False,
        "games": len(games),
        "total_plays": len(plays),
        "mka": summarize_team(plays, "mka"),
        "opponent": summarize_team(plays, "opponent"),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
