"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""
import pytest
from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)


def test_parse_time_regular_time():
    assert parse_time("14:21") == 861
    with pytest.raises(ValueError):
        assert parse_time("24:59")
    with pytest.raises(ValueError):
        assert parse_time("ggg:hhh")
    assert parse_time("9:05") == 545
    assert parse_time("09:05") == 545
    assert parse_time("9:5") == 545
    with pytest.raises(ValueError):
        assert parse_time("23:60")
    with pytest.raises(ValueError):
        assert parse_time("123:223")
    with pytest.raises(ValueError):
        assert parse_time("12;23")
    


def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)


def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5)
    ]


def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
        ("Düsseldorf", 800, 10.0),
    ]

    assert average_temperature(measurements, "Köln") == 15.0
    with pytest.average_temperature(ValueError):
        assert average_temperature(measurements,"köln")
    with pytest.average_temperature(ValueError):
        assert average_temperature(measurements, "düsseldorf")
    with pytest.average_temperature(ValueError):
        assert average_temperature(measurements, "paris")
    with pytest.average_temperature(ValueError):
        assert average_temperature(measurements, "london")   
    assert average_temperature(measurements, "Düsseldorf") == 10.0


def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)


