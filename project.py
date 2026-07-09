import csv
import sys
import random
import os

# Inicialize lists for teams and players and match stats

players = []
teams = []

match_stats = {
    "home_goals" : 0,
    "away_goals" : 0,
    "home_shots" : 0,
    "away_shots" : 0,
    "home_corners" : 0,
    "away_corners" : 0
}

# Loading data from .csv files

with open("data/players.csv", "r", encoding="utf-8") as players_file:
    players_reader = csv.DictReader(players_file)
    for row in players_reader:
        players.append(row)


with open("data/teams.csv", "r", encoding="utf-8") as teams_file:
    teams_reader = csv.DictReader(teams_file)
    for row in teams_reader:
        teams.append(row)

#
#  Main flow
#

def main():
    try:
        home_team, away_team = pick_teams(teams)
 #      print(f'{home_team['team_name']} vs. {away_team['team_name']}')
        print("═" * 70)
        print(f"{home_team['team_name']:^35} vs. {away_team['team_name']:^35}")
        print("═" * 70)
        simulate_match(simulate_duration(), match_stats, home_team, away_team, players)
        end_match_summary(match_stats, home_scorers, away_scorers, home_team, away_team)
    except ValueError:
        sys.exit("Incorrect or missing value")




def pick_teams(teams):
    for team in teams:
        print(f"{team['id_team']}. {team['team_name']}")

    # Dictionaries for output

    home_team = None
    away_team = None

    # User input
    print("=" * 55)
    home_id = input("Insert home team number: ")
    away_id = input("Insert away team number: ")
    print("=" * 55)
    os.system("clear")

    # Load correct team info into dictionary

    if home_id == away_id:
        sys.exit("Can't choose same team twice!")
    elif not home_id.isdigit() or not away_id.isdigit():
        raise ValueError
    elif home_id == None or away_id == None:
        raise ValueError
    else:
        for team in teams:
            if team['id_team'] == home_id:
                home_team = team
            elif team['id_team'] == away_id:
                away_team = team
        return home_team, away_team

# Defines what happened in each minute of the match

def simulate_event(home_team,away_team):
    event = random.random()
    attacker = attacking_team(home_team, away_team)
    if event <= 0.6:
        return "nothing"

    elif event <= 0.75:
        if attacker == "home":
            return "home_corner"
        else:
            return "away_corner"

    else:
        if attacker == "home":
            return "home_shot"
        else:
            return "away_shot"


# Random pick attacking team

def attacking_team(home_team,away_team):

    total = int(home_team['attack']) + int(away_team['attack'])

    probability = int(home_team['attack']) / total

    if random.random() < probability:
        return "home"
    else:
        return "away"

# Randomize scoring goal

def is_goal(attacker, defender):

    attack = int(attacker['attack'])
    defence = int(defender['defence'])

    probability = 0.05 + (attack - defence) * 0.003

    probability = max(0.05, min(probability , 0.4))

    return random.random() < probability

# Randomize goal scorer

def goal_scorer(scoring_team, players):
    team = scoring_team['id_team']

    team_players = []

    for player in players:
        if player['id_team'] == team and not player['position'] == "GK":
            team_players.append(player)

    scorer = random.choice(team_players)
    return scorer['player_name']

# Randomize stoppage time

def simulate_duration(duration = 90):
    match_duration = int(duration) + random.randint(1,9)
    return match_duration

# Match flow
home_scorers = []
away_scorers = []

def simulate_match(match_duration, match_stats, home_team, away_team, players):
    for minute in range(1, match_duration + 1):
        event = simulate_event(home_team, away_team)

        if event == "nothing":
            pass
        elif event == "home_corner":
            match_stats['home_corners'] += 1
            print(f"{minute}'🚩({match_stats['home_corners']}:{match_stats['away_corners']}) {home_team['team_name']}")

        elif event == "away_corner":
            match_stats['away_corners'] += 1
           # print(f"{minute}'🚩({match_stats['home_corners']}:{match_stats['away_corners']}) {away_team['team_name']}")
            text = (
                f"{away_team['team_name']} "
                f"({match_stats['home_corners']}:{match_stats['away_corners']}) "
                f"🚩 {minute}'"
            )

            print(f"{text:>70}")

        elif event == "home_shot":
            match_stats['home_shots'] += 1
            if is_goal(home_team,away_team) == True:
                match_stats['home_goals'] += 1
                scorer = goal_scorer(home_team, players)
                home_scorers.append({
                    "player": scorer,
                    "minute": minute
                })
                print(f"{minute}'⚽ ({match_stats['home_goals']}:{match_stats['away_goals']}) {scorer}")
            else:
                pass

        elif event == "away_shot":
            match_stats['away_shots'] += 1
            if is_goal(away_team, home_team) == True:
                match_stats['away_goals'] += 1
                scorer = goal_scorer(away_team, players)
                away_scorers.append({
                    "player": scorer,
                    "minute": minute
                })
               # print(f"{minute}'⚽ ({match_stats['home_goals']}:{match_stats['away_goals']}) {scorer}")
                text = f"{scorer} ({match_stats['home_goals']}:{match_stats['away_goals']}) ⚽ {minute}'"
                print(f"{text:>70}")
            else:
                pass
    return match_stats, home_scorers, away_scorers

# Final results print

def end_match_summary(match_stats, home_scorers, away_scorers, home_team, away_team):
    print("═" * 70)
    print(f"{'⏱️ FULL TIME':^70}")
    print("═" * 70)
    print()
    print(f"{home_team['team_name']:<25} {match_stats['home_goals']} : {match_stats['away_goals']} {away_team['team_name']:>25}")
    print()
    print("⚽ Goals")
    print("-" * 70)

    print(home_team["team_name"])
    for scorer in home_scorers:
        print(f"{scorer['minute']:>2}'  {scorer['player']}")

    print()

    print(away_team["team_name"])
    for scorer in away_scorers:
        print(f"{scorer['minute']:>2}'  {scorer['player']}")
    print("\n📊 Match Statistics")
    print("-" * 70)

    print(f"{'Shots':<15}{match_stats['home_shots']:>3} : {match_stats['away_shots']:<3}")
    print(f"{'Corners':<15}{match_stats['home_corners']:>3} : {match_stats['away_corners']:<3}")
    print("=" * 70)


if __name__ == "__main__":
    main()
