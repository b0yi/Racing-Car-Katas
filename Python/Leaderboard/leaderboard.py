from collections import defaultdict


class Leaderboard(object):
    """
    Represents a leaderboard for races, calculating driver points and rankings.
    """

    def __init__(self, races):
        """
        Initializes the leaderboard with a list of races.

        :param races: List of Race objects.
        """
        self.races = races

    def driver_points(self):
        """
        Calculates total points for each driver across all races.

        :return: Dict of driver names to total points.
        """
        driver_points = defaultdict(int)
        for race in self.races:
            self._add_race_points(driver_points, race)
        return driver_points

    def _add_race_points(self, driver_points, race):
        """
        Accumulates points for drivers in a single race.

        :param driver_points: Dict to update with points.
        :param race: Race object.
        """
        for driver in race.results:
            name = race.driver_name(driver)
            driver_points[name] += race.points(driver)

    def driver_rankings(self):
        """
        Returns the driver names sorted by points in descending order.

        :return: List of driver names.
        """
        rankings = sorted(self.driver_points().items(), key=lambda item: item[1], reverse=True)
        return [name for (name, points) in rankings]


class Driver(object):
    """
    Represents a driver with name and country.
    """

    def __init__(self, name, country):
        """
        Initializes a driver.

        :param name: Driver's name.
        :param country: Driver's country.
        """
        self.name = name
        self.country = country


class SelfDrivingCar(Driver):
    """
    Represents a self-driving car, inheriting from Driver.
    """

    def __init__(self, algorithm_version, company):
        """
        Initializes a self-driving car.

        :param algorithm_version: Version of the algorithm.
        :param company: Company name.
        """
        Driver.__init__(self, None, company)
        self.algorithm_version = algorithm_version


class Race(object):
    """
    Represents a race with results and points system.
    """

    _points = [25, 18, 15]

    def __init__(self, name, results):
        """
        Initializes a race.

        :param name: Name of the race.
        :param results: List of Driver objects in order.
        """
        self.name = name
        self.results = results
        self.driver_names = self._build_driver_names()

    def _build_driver_names(self):
        """
        Builds a dictionary mapping drivers to their display names.

        :return: Dict of driver to name.
        """
        driver_names = {}
        for driver in self.results:
            name = driver.name
            if isinstance(driver, SelfDrivingCar):
                name = "Self Driving Car - {} ({})".format(driver.country, driver.algorithm_version)
            driver_names[driver] = name
        return driver_names

    def points(self, driver):
        """
        Returns points for a driver based on their position.

        :param driver: Driver object.
        :return: Points as int.
        """
        try:
            position = self.results.index(driver)
            return Race._points[position]
        except (ValueError, IndexError):
            return 0

    def driver_name(self, driver):
        """
        Returns the display name for a driver.

        :param driver: Driver object.
        :return: Display name as str.
        """
        return self.driver_names.get(driver, "")
