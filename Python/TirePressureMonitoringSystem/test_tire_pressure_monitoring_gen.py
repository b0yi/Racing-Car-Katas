import pytest
from unittest.mock import patch, MagicMock
from tire_pressure_monitoring import Alarm

def test_init():
    alarm = Alarm()
    assert alarm._low_pressure_threshold == 17
    assert alarm._high_pressure_threshold == 21
    assert alarm._is_alarm_on == False

def test_check_pressure_within_range():
    with patch('tire_pressure_monitoring.Sensor') as mock_sensor_class:
        mock_sensor = MagicMock()
        mock_sensor.pop_next_pressure_psi_value.return_value = 19
        mock_sensor_class.return_value = mock_sensor
        alarm = Alarm()
        alarm.check()
        assert alarm.is_alarm_on == False

def test_check_pressure_below_low():
    with patch('tire_pressure_monitoring.Sensor') as mock_sensor_class:
        mock_sensor = MagicMock()
        mock_sensor.pop_next_pressure_psi_value.return_value = 16
        mock_sensor_class.return_value = mock_sensor
        alarm = Alarm()
        alarm.check()
        assert alarm.is_alarm_on == True

def test_check_pressure_above_high():
    with patch('tire_pressure_monitoring.Sensor') as mock_sensor_class:
        mock_sensor = MagicMock()
        mock_sensor.pop_next_pressure_psi_value.return_value = 22
        mock_sensor_class.return_value = mock_sensor
        alarm = Alarm()
        alarm.check()
        assert alarm.is_alarm_on == True

def test_is_alarm_on_property():
    alarm = Alarm()
    assert alarm.is_alarm_on == False
    alarm._is_alarm_on = True
    assert alarm.is_alarm_on == True