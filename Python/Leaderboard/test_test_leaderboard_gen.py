import pytest

from leaderboard import *

# Test Data found via http://en.wikipedia.org/wiki/2015_Formula_One_season
driver1 = Driver(name="Nico Rosberg", country="DE")
driver2 = Driver(name="Lewis Hamilton", country="UK")
driver3 = Driver(name="Sebastian Vettel", country="DE")
driver4 = SelfDrivingCar(algorithm_version = "1.2", company="Acme")

race1 = Race("Australian Grand Prix", [driver1, driver2, driver3])
race2 = Race("Malaysian Grand Prix", [driver3, driver2, driver1])
race3 = Race("Chinese Grand Prix", [driver2, driver1, driver3])
race4 = Race("Fictional Grand Prix", [driver1, driver2, driver4])
race5 = Race("Fictional Grand Prix", [driver4, driver2, driver1])
driver4.algorithm_version = "1.3"
race6 = Race("Fictional Grand Prix", [driver2, driver1, driver4])

sample_leaderboard1 = Leaderboard(races=[race1, race2, race3])
sample_leaderboard2 = Leaderboard(races=[race4, race5, race6])

def test_winner():
    assert sample_leaderboard1.driver_rankings()[0] == "Lewis Hamilton"

def test_driver_points():
    assert sample_leaderboard1.driver_points()["Lewis Hamilton"] == 18+18+25

def test_race_driver_points():
    assert race1.points(driver1) == 25
    assert race1.points(driver2) == 18
    assert race1.points(driver3) == 15