from sensor import Sensor

LOW_PRESSURE_THRESHOLD = 17
HIGH_PRESSURE_THRESHOLD = 21

class Alarm:
    """
    Monitors tire pressure using a sensor and triggers an alarm if the pressure
    falls below the low threshold or exceeds the high threshold.
    """

    def __init__(self):
        """
        Initialize the Alarm with predefined pressure thresholds and a sensor.
        """
        self._low_pressure_threshold = LOW_PRESSURE_THRESHOLD
        self._high_pressure_threshold = HIGH_PRESSURE_THRESHOLD
        self._sensor = Sensor()
        self._is_alarm_on = False
        
    def _is_pressure_out_of_range(self, pressure_psi):
        """
        Check if the given pressure is outside the acceptable range.
        
        Args:
            pressure_psi (float): The pressure value in PSI.
        
        Returns:
            bool: True if pressure is out of range, False otherwise.
        """
        return pressure_psi < self._low_pressure_threshold or pressure_psi > self._high_pressure_threshold
        
    def check(self):
        """
        Retrieve the next pressure value from the sensor and set the alarm
        if the pressure is out of the acceptable range.
        """
        pressure_psi = self._sensor.pop_next_pressure_psi_value()
        if self._is_pressure_out_of_range(pressure_psi):
            self._is_alarm_on = True

    @property
    def is_alarm_on(self):
        """
        Property to check if the alarm is currently on.
        
        Returns:
            bool: True if the alarm is on, False otherwise.
        """
        return self._is_alarm_on
