import unittest

from leaderboard import *

class LeaderboardTest(unittest.TestCase):
    """
    Test suite for Leaderboard functionality.
    """

    def setUp(self):
        """
        Set up test data for leaderboard tests.
        """
        # Test Data found via http://en.wikipedia.org/wiki/2015_Formula_One_season
        self.driver1 = Driver(name="Nico Rosberg", country="DE")
        self.driver2 = Driver(name="Lewis Hamilton", country="UK")
        self.driver3 = Driver(name="Sebastian Vettel", country="DE")
        self.driver4 = SelfDrivingCar(algorithm_version="1.2", company="Acme")

        self.race1 = Race("Australian Grand Prix", [self.driver1, self.driver2, self.driver3])
        self.race2 = Race("Malaysian Grand Prix", [self.driver3, self.driver2, self.driver1])
        self.race3 = Race("Chinese Grand Prix", [self.driver2, self.driver1, self.driver3])
        self.race4 = Race("Fictional Grand Prix", [self.driver1, self.driver2, self.driver4])
        self.race5 = Race("Fictional Grand Prix", [self.driver4, self.driver2, self.driver1])
        self.driver4.algorithm_version = "1.3"
        self.race6 = Race("Fictional Grand Prix", [self.driver2, self.driver1, self.driver4])

        self.sample_leaderboard1 = Leaderboard(races=[self.race1, self.race2, self.race3])
        self.sample_leaderboard2 = Leaderboard(races=[self.race4, self.race5, self.race6])

    def test_winner(self):
        """
        Test that the winner is correctly identified.
        """
        self.assertEquals("Lewis Hamilton", self.sample_leaderboard1.driver_rankings()[0])

    def test_driver_points(self):
        """
        Test that driver points are correctly calculated.
        """
        self.assertEquals(18 + 18 + 25, self.sample_leaderboard1.driver_points()["Lewis Hamilton"])

class RaceTest(unittest.TestCase):
    """
    Test suite for Race functionality.
    """

    def setUp(self):
        """
        Set up test data for race tests.
        """
        self.driver1 = Driver(name="Nico Rosberg", country="DE")
        self.driver2 = Driver(name="Lewis Hamilton", country="UK")
        self.driver3 = Driver(name="Sebastian Vettel", country="DE")
        self.race1 = Race("Australian Grand Prix", [self.driver1, self.driver2, self.driver3])

    def test_driver_points(self):
        """
        Test that points are correctly assigned to drivers in a race.
        """
        self.assertEquals(25, self.race1.points(self.driver1))
        self.assertEquals(18, self.race1.points(self.driver2))
        self.assertEquals(15, self.race1.points(self.driver3))

if __name__ == "__main__":
    unittest.main()
