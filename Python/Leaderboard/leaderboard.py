from collections import defaultdict


class Leaderboard(object):
    """
    Represents a leaderboard for races, calculating driver points and rankings.
    """

    def __init__(self, races):
        """
        Initialize the Leaderboard with a list of races.

        Args:
            races (list): A list of Race objects.
        """
        self.races = races

    def driver_points(self):
        """
        Calculate total points for each driver across all races.

        Returns:
            dict: A dictionary with driver names as keys and total points as values.
        """
        driver_points = defaultdict(int)
        for race in self.races:
            for driver in race.results:
                name = race.driver_name(driver)
                driver_points[name] += race.points(driver)
        return driver_points

    def driver_rankings(self):
        """
        Return a list of driver names sorted by points in descending order.

        Returns:
            list: A list of driver names in ranking order.
        """
        rankings = sorted(self.driver_points().items(), key=lambda x: x[1], reverse=True)
        return [name for (name, points) in rankings]


class Driver(object):
    """
    Represents a driver with name and country.
    """

    def __init__(self, name, country):
        """
        Initialize a Driver with name and country.

        Args:
            name (str): The driver's name.
            country (str): The driver's country.
        """
        self.name = name
        self.country = country


class SelfDrivingCar(Driver):
    """
    Represents a self-driving car, inheriting from Driver.
    """

    def __init__(self, algorithm_version, company):
        """
        Initialize a SelfDrivingCar with algorithm version and company.

        Args:
            algorithm_version (str): The algorithm version.
            company (str): The company name.
        """
        super().__init__(None, company)
        self.algorithm_version = algorithm_version


class Race(object):
    """
    Represents a race with results and points system.
    """

    _points = [25, 18, 15]

    def __init__(self, name, results):
        """
        Initialize a Race with name and results, setting up driver names.

        Args:
            name (str): The name of the race.
            results (list): A list of Driver objects in finishing order.
        """
        self.name = name
        self.results = results
        self.driver_names = {driver: self._get_driver_name(driver) for driver in results}

    def _get_driver_name(self, driver):
        """
        Get the display name for a driver.

        Args:
            driver (Driver): The driver object.

        Returns:
            str: The display name for the driver.
        """
        if isinstance(driver, SelfDrivingCar):
            return f"Self Driving Car - {driver.country} ({driver.algorithm_version})"
        return driver.name

    def points(self, driver):
        """
        Return points for a driver based on their position.

        Args:
            driver (Driver): The driver object.

        Returns:
            int: The points awarded to the driver.
        """
        return Race._points[self.results.index(driver)]

    def driver_name(self, driver):
        """
        Return the name of the driver.

        Args:
            driver (Driver): The driver object.

        Returns:
            str: The name of the driver.
        """
        return self.driver_names[driver]
