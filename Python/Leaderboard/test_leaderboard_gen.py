import pytest
import leaderboard

def test_race_points():
    d1 = leaderboard.Driver("Alice", "USA")
    d2 = leaderboard.Driver("Bob", "UK")
    race = leaderboard.Race("Race1", [d1, d2])
    assert race.points(d1) == 25
    assert race.points(d2) == 18

def test_race_driver_name():
    d1 = leaderboard.Driver("Alice", "USA")
    sdc = leaderboard.SelfDrivingCar("v1.0", "Tesla")
    race = leaderboard.Race("Race1", [d1, sdc])
    assert race.driver_name(d1) == "Alice"
    assert race.driver_name(sdc) == "Self Driving Car - Tesla (v1.0)"

def test_race_points_more_than_three():
    d1 = leaderboard.Driver("A", "C")
    d2 = leaderboard.Driver("B", "C")
    d3 = leaderboard.Driver("C", "C")
    d4 = leaderboard.Driver("D", "C")
    race = leaderboard.Race("R", [d1, d2, d3, d4])
    assert race.points(d1) == 25
    assert race.points(d2) == 18
    assert race.points(d3) == 15
    with pytest.raises(IndexError):
        race.points(d4)

def test_leaderboard_driver_points():
    d1 = leaderboard.Driver("Alice", "USA")
    d2 = leaderboard.Driver("Bob", "UK")
    race1 = leaderboard.Race("Race1", [d1, d2])
    race2 = leaderboard.Race("Race2", [d2, d1])
    lb = leaderboard.Leaderboard([race1, race2])
    points = lb.driver_points()
    assert points["Alice"] == 43
    assert points["Bob"] == 43

def test_leaderboard_driver_rankings():
    d1 = leaderboard.Driver("Alice", "USA")
    d2 = leaderboard.Driver("Bob", "UK")
    race1 = leaderboard.Race("Race1", [d1, d2])
    race2 = leaderboard.Race("Race2", [d2, d1])
    lb = leaderboard.Leaderboard([race1, race2])
    rankings = lb.driver_rankings()
    assert rankings == ["Alice", "Bob"]

def test_leaderboard_with_self_driving_car():
    d1 = leaderboard.Driver("Alice", "USA")
    sdc = leaderboard.SelfDrivingCar("v1.0", "Tesla")
    race = leaderboard.Race("Race1", [d1, sdc])
    lb = leaderboard.Leaderboard([race])
    points = lb.driver_points()
    assert points["Alice"] == 25
    assert points["Self Driving Car - Tesla (v1.0)"] == 18
    rankings = lb.driver_rankings()
    assert rankings == ["Alice", "Self Driving Car - Tesla (v1.0)"]