
# Copyright 2026 Gripen-628
# SPDX-License-Identifier: Apache-2.0

import pytest

from ros2_sensor_guard.sensor_guard import classify_sensor_value


def test_normal_value():
    assert classify_sensor_value(25.0) == 'NORMAL'


def test_warning_value():
    assert classify_sensor_value(65.0) == 'WARNING'


def test_error_value():
    assert classify_sensor_value(90.0) == 'ERROR'


def test_warning_boundary():
    assert classify_sensor_value(50.0) == 'WARNING'


def test_error_boundary():
    assert classify_sensor_value(80.0) == 'ERROR'


def test_nan_value():
    assert classify_sensor_value(float('nan')) == 'INVALID'


def test_infinity_value():
    assert classify_sensor_value(float('inf')) == 'INVALID'


def test_negative_infinity_value():
    assert classify_sensor_value(float('-inf')) == 'INVALID'


def test_custom_thresholds():
    assert classify_sensor_value(
        30.0,
        warning_threshold=20.0,
        error_threshold=40.0
    ) == 'WARNING'


def test_invalid_thresholds():
    with pytest.raises(ValueError):
        classify_sensor_value(
            30.0,
            warning_threshold=80.0,
            error_threshold=50.0
        )
