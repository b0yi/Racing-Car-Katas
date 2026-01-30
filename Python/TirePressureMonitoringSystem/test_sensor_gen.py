import pytest
import sensor

def test_offset():
    assert sensor.Sensor._OFFSET == 16

def test_sample_pressure():
    for _ in range(100):
        val = sensor.Sensor.sample_pressure()
        assert 0 <= val <= 6

def test_pop_next_pressure_psi_value():
    s = sensor.Sensor()
    for _ in range(100):
        val = s.pop_next_pressure_psi_value()
        assert 16 <= val <= 22