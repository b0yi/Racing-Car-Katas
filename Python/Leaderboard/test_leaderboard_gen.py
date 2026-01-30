import pytest
from leaderboard import Leaderboard, Driver, SelfDrivingCar, Race


def test_driver_points_single_race():
    driver1 = Driver("Alice", "USA")
    driver2 = Driver("Bob", "UK")
    race = Race("Race1", [driver1, driver2])
    leaderboard = Leaderboard([race])
    points = leaderboard.driver_points()
    assert points == {"Alice": 25, "Bob": 18}


def test_driver_points_multiple_races():
    driver1 = Driver("Alice", "USA")
    driver2 = Driver("Bob", "UK")
    race1 = Race("Race1", [driver1, driver2])
    race2 = Race("Race2", [driver2, driver1])
    leaderboard = Leaderboard([race1, race2])
    points = leaderboard.driver_points()
    assert points == {"Alice": 25 + 18, "Bob": 18 + 25}


def test_driver_rankings_single_race():
    driver1 = Driver("Alice", "USA")
    driver2 = Driver("Bob", "UK")
    race = Race("Race1", [driver1, driver2])
    leaderboard = Leaderboard([race])
    rankings = leaderboard.driver_rankings()
    assert rankings == ["Alice", "Bob"]


def test_driver_rankings_multiple_races():
    driver1 = Driver("Alice", "USA")
    driver2 = Driver("Bob", "UK")
    race1 = Race("Race1", [driver1, driver2])
    race2 = Race("Race2", [driver2, driver1])
    leaderboard = Leaderboard([race1, race2])
    rankings = leaderboard.driver_rankings()
    assert rankings == ["Alice", "Bob"]


def test_self_driving_car_points():
    driver1 = Driver("Alice", "USA")
    sdc = SelfDrivingCar("v1.0", "Tesla")
    race = Race("Race1", [driver1, sdc])
    leaderboard = Leaderboard([race])
    points = leaderboard.driver_points()
    expected_name = "Self Driving Car - Tesla (v1.0)"
    assert points == {"Alice": 25, expected_name: 18}


def test_self_driving_car_rankings():
    driver1 = Driver("Alice", "USA")
    sdc = SelfDrivingCar("v1.0", "Tesla")
    race = Race("Race1", [driver1, sdc])
    leaderboard = Leaderboard([race])
    rankings = leaderboard.driver_rankings()
    expected_name = "Self Driving Car - Tesla (v1.0)"
    assert rankings == ["Alice", expected_name]


def test_race_with_four_drivers_raises_index_error():
    driver1 = Driver("Alice", "USA")
    driver2 = Driver("Bob", "UK")
    driver3 = Driver("Charlie", "Germany")
    driver4 = Driver("Dave", "France")
    race = Race("Race1", [driver1, driver2, driver3, driver4])
    leaderboard = Leaderboard([race])
    with pytest.raises(IndexError):
        leaderboard.driver_points()


def test_race_points_method():
    driver1 = Driver("Alice", "USA")
    driver2 = Driver("Bob", "UK")
    driver3 = Driver("Charlie", "Germany")
    race = Race("Race1", [driver1, driver2, driver3])
    assert race.points(driver1) == 25
    assert race.points(driver2) == 18
    assert race.points(driver3) == 15


def test_race_driver_name():
    driver1 = Driver("Alice", "USA")
    sdc = SelfDrivingCar("v1.0", "Tesla")
    race = Race("Race1", [driver1, sdc])
    assert race.driver_name(driver1) == "Alice"
    assert race.driver_name(sdc) == "Self Driving Car - Tesla (v1.0)"


def test_driver_points_empty_races():
    leaderboard = Leaderboard([])
    points = leaderboard.driver_points()
    assert points == {}


def test_driver_rankings_empty_races():
    leaderboard = Leaderboard([])
    rankings = leaderboard.driver_rankings()
    assert rankings == []