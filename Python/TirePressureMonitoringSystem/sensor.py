import random

class Sensor(object):
    """
    Sensor class for simulating tire pressure readings.
    The reading of the pressure value from the sensor is simulated in this implementation.
    Because the focus of the exercise is on the other class.
    """

    _OFFSET = 16
        
    def pop_next_pressure_psi_value(self):
        """
        Pops the next pressure PSI value from the sensor.
        
        Returns:
            float: The pressure value in PSI, adjusted by the offset.
        """
        pressure_telemetry_value = self.sample_pressure()
        return Sensor._OFFSET + pressure_telemetry_value

    @staticmethod
    def sample_pressure():
        """
        Samples the pressure value, simulating a real sensor in a real tire.
        
        Returns:
            float: The sampled pressure telemetry value.
        """
        # placeholder implementation that simulate a real sensor in a real tire
        pressure_telemetry_value = 6 * random.random() * random.random()
        return pressure_telemetry_value
