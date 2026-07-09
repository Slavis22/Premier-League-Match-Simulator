import pytest
from project import attacking_team, is_goal, simulate_duration, simulate_event

def test_simulate_duration():
    assert 91 <= simulate_duration() <= 99

def test_attacking_team():
    home = {"attack": "90"}
    away = {"attack": "80"}

    result = attacking_team(home, away)

    assert result in ["home", "away"]

def test_is_goal():
    attacker = {"attack": "88"}
    defender = {"defence": "88"}

    result = is_goal(attacker, defender)

    assert type(result) == bool

def test_simulate_event():
    home = {"attack": "88"}
    away = {"attack": "88"}

    result = simulate_event(home, away)

    assert result in [
        "nothing",
        "home_corner",
        "away_corner",
        "home_shot",
        "away_shot",
    ]
